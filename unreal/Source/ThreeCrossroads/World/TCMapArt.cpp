#include "World/TCMapArt.h"

namespace TCMapArt
{
	using namespace TCScatterCore;

	namespace
	{
		enum class ECrop { Wheat, Stubble, Orchard, Hay };

		// Headlands follow the village lanes. A skew of +1 moves the south
		// end one cell east. The last cell along both axes belongs to the plot.
		struct FPlot
		{
			ECrop Crop;
			int X0, Y0, X1, Y1, Skew;
			int Left(int Y) const { return X0 + (int)std::round(double(Y - Y0) * Skew / (Y1 - Y0)); }
			bool Contains(int X, int Y) const
			{
				if (Y < Y0 || Y > Y1) return false;
				const int U = X - Left(Y);
				return U >= 0 && U <= X1 - X0;
			}
		};
		constexpr FPlot Farms[] = {
			// West fruit farm, granary lane and the little close above the village
			{ECrop::Orchard,  3,  4, 15, 18,  0}, {ECrop::Hay,      4, 20,  9, 31, -2},
			{ECrop::Stubble, 17, 16, 27, 20, -1}, {ECrop::Wheat,   27,  3, 30, 12,  0},
			{ECrop::Wheat,   11, 30, 15, 41, -1}, {ECrop::Hay,     16, 36, 18, 40, -1},
			// East ridge and the row of poplars by the mill
			{ECrop::Stubble, 51,  2, 58,  5,  0}, {ECrop::Wheat,   64,  4, 75, 10,  1},
			{ECrop::Orchard, 65, 13, 76, 20, -1}, {ECrop::Hay,     53, 15, 62, 20,  1},
			{ECrop::Stubble, 68, 25, 75, 31, -3}, {ECrop::Wheat,   65, 33, 68, 46,  2},
			// The paired pastures behind the southern approaches
			{ECrop::Hay,      3, 44, 11, 48,  0}, {ECrop::Stubble, 69, 44, 77, 47,  0},
			{ECrop::Wheat,    4, 68, 16, 75,  1}, {ECrop::Orchard, 19, 61, 28, 65,  1},
			{ECrop::Stubble, 30, 65, 35, 75,  0}, {ECrop::Hay,     44, 67, 51, 75,  0},
			{ECrop::Orchard, 52, 62, 59, 66, -1}, {ECrop::Stubble, 62, 67, 66, 76, -1},
			{ECrop::Wheat,   68, 68, 76, 75,  0}
		};
		const FPlot* Farm(int X, int Y)
		{
			for (const FPlot& Plot : Farms) if (Plot.Contains(X, Y)) return &Plot;
			return nullptr;
		}

		// Small ellipses nest the market courts between the actual houses.
		float Oval(int X, int Y, int Cx, int Cy, double Rx, double Ry)
		{
			const double U = (X - Cx) / Rx, V = (Y - Cy) / Ry;
			return (float)std::clamp(2.8 * (1.0 - U * U - V * V), 0.0, 1.0);
		}

		// Long swathes of beech among the spruce in the lee of the ridges.
		double Beech(int X, int Y)
		{
			const double Bend = X + std::sin(Y * 0.112) * 4;
			return std::clamp(0.41 + 0.34 * std::sin(Bend * 0.186 - Y * 0.068) +
				0.24 * std::cos(Y * 0.216 + X * 0.09) + 0.10 * std::sin((Bend - Y) * 0.52), 0.0, 1.0);
		}
	}

	FSurface Ground(EPlace Place, int X, int Y, const uint8_t* Cells, int W, int H)
	{
		FSurface Out;
		if (Place == EPlace::Generic) return Out;
		const char Cell = Cells[Y * W + X];
		if (Cell != '.' && Cell != 'O' && Cell != 'D' && Cell != 'B' && Cell != 'H') return Out;
		if (Place == EPlace::Crossroads)
		{
			if (Cell == '.')
			{
				if (const FPlot* Plot = Farm(X, Y))
				{
					Out.R = Plot->Crop == ECrop::Wheat ? 1.f : 0.f;
					Out.G = Plot->Crop == ECrop::Stubble ? 1.f : 0.f;
					Out.B = Plot->Crop == ECrop::Orchard ? 1.f : Plot->Crop == ECrop::Hay ? 0.55f : 0.f;
				}
			}
			Out.Paving = std::max({Oval(X,Y,40,40,8,7), Oval(X,Y,40,61,9,5),
				Oval(X,Y,22,29,7,6), Oval(X,Y,58,29,7,6)});
		}
		else
		{
			Out.R = Cell == 'O' ? 1.f : 0.f;
			Out.G = (float)Beech(X,Y);
			for (int Dy = -3; Dy <= 3; ++Dy) for (int Dx = -3; Dx <= 3; ++Dx)
			{
				if (X+Dx < 0 || X+Dx >= W || Y+Dy < 0 || Y+Dy >= H) continue;
				const char Near = Cells[(Y+Dy) * W + X+Dx];
				if (Near == 'W' || Near == 'F')
					Out.B = std::max(Out.B, 1.1f - 0.10f * (Dx*Dx + Dy*Dy));
			}
			Out.Paving = std::max({Oval(X,Y,26,39,5,9), Oval(X,Y,83,60,5,9),
				Oval(X,Y,16,16,6,4), Oval(X,Y,93,83,6,4)});
		}
		return Out;
	}

	void Landscape(EPlace Place, const FScatterMap& Map, std::vector<FCandidate>& Props)
	{
		if (Place == EPlace::Generic || Map.bWorld) return;
		const auto Paths = PathSegments(Map);
		auto CloseTo = [](int X, int Y, const std::vector<FCellXY>& Points, double Metres)
		{
			for (FCellXY P : Points)
				if (std::hypot(double(X) - P.X, double(Y) - P.Y) * CellMetres < Metres) return true;
			return false;
		};
		const bool bForest = Place == EPlace::Hurtgen;
		// Keep the woodland cells and existing cap. Reduce overhead cover along
		// lanes, around the fords and on the clear side of a village street.
		for (FCandidate& C : Props)
		{
			if (!C.bWood) continue;
			bool bEdge = false, bWet = false, bRoad = false;
			for (int Dy = -1; Dy <= 1; ++Dy) for (int Dx = -1; Dx <= 1; ++Dx)
			{
				const char Ch = Map.RowAt(C.Cx + Dx, C.Cy + Dy);
				bWet |= Ch == 'W' || Ch == 'F';
				bRoad |= Ch == 'D' || Ch == '=' || Ch == 'B';
				bEdge |= Ch != 'O';
			}
			const bool bClearing = bRoad || CloseTo(C.Cx,C.Cy,Map.Points,PointRadius + 2) ||
				CloseTo(C.Cx,C.Cy,Map.Spawns,ReinforceRadius);
			if (bClearing || bWet)
			{
				const double Mix = Fraction(C.Cx,C.Cy,191);
				C.Kind = bWet && Mix < 0.38 ? EProp::Rocks : Mix < 0.8 ? EProp::Bush : EProp::Pine;
				if (C.Kind == EProp::Pine) C.Scale *= 0.69;
				if (C.Kind == EProp::Rocks) C.Scale *= 1.3;
			}
			else
			{
				const double Pine = bForest ? 0.98 - 0.82 * Beech(C.Cx,C.Cy) : 0.18;
				C.Kind = Fraction(C.Cx,C.Cy,192) < Pine ? EProp::Pine : EProp::Deciduous;
				C.Scale *= bEdge ? 0.82 : bForest ? 1.13 : 1.0;
			}
		}
		if (bForest) return;

		// Replace the random scatter inside each parcel. Keep fences anchored to hedges,
		// houses' supplies, and any woodland or water that the parcel goes around.
		Props.erase(std::remove_if(Props.begin(), Props.end(), [](const FCandidate& C)
		{
			return !C.bWood && C.AnchorX < 0 && Farm(C.Cx,C.Cy);
		}), Props.end());
		std::vector<uint8_t> Filled((size_t)Map.W * Map.H, 0);
		for (const FCandidate& C : Props) Filled[C.Cy * Map.W + C.Cx] = 1;
		auto Add = [&](EProp Kind, int X, int Y, double Scale, double Yaw)
		{
			if (X < 2 || Y < 2 || X >= Map.W - 2 || Y >= Map.H - 2 || Filled[Y * Map.W + X]) return;
			for (int Dy = -1; Dy <= 1; ++Dy) for (int Dx = -1; Dx <= 1; ++Dx)
				if (Map.RowAt(X + Dx, Y + Dy) != '.') return;
			if (CloseTo(X,Y,Map.Spawns,ReinforceRadius + 5.4) || CloseTo(X,Y,Map.Points,PointRadius + 5.4)) return;
			FCandidate C;
			C.Kind = Kind; C.Cx = X; C.Cy = Y; C.Scale = Scale; C.Angle = Yaw;
			C.Seed = Hash(X,Y,193);
			C.X = (X + 0.5) * CellMetres; C.Z = (Y + 0.5) * CellMetres;
			if (PropTall(Kind)) for (const FSegment& Path : Paths)
				if (DistanceToSegment(C.X,C.Z,Path) < 4.4) return;
			C.bOrchard = Kind == EProp::Deciduous;
			Filled[Y * Map.W + X] = 1;
			Props.push_back(C);
		};
		for (const FPlot& Plot : Farms)
		{
			for (int Y = Plot.Y0; Y <= Plot.Y1; ++Y) for (int U = 0; U <= Plot.X1 - Plot.X0; ++U)
			{
				const int X = Plot.Left(Y) + U, V = Y - Plot.Y0;
				const double Variation = Fraction(X,Y,194);
				if (Plot.Crop == ECrop::Wheat)
					Add(EProp::Crop,X,Y,0.8 + Variation*0.18,0);
				else if (Plot.Crop == ECrop::Orchard && U % 3 == 1 && V % 3 == 1)
					Add(EProp::Deciduous,X,Y,0.40 + Variation*0.09,Variation*2*Pi);
				else if (Plot.Crop == ECrop::Hay && (U == 1 || U == 3) && V == 2)
					Add(EProp::Haystack,X,Y,0.82 + Variation*0.14,Variation*0.4);
				else if (Plot.Crop != ECrop::Stubble && Variation < 0.22)
					Add(EProp::Grass,X,Y,0.85,Variation * 6);
			}
		}
		for (int I = 0; I < 5; ++I)
		{
			Add(EProp::Poplar,  4 + 2*I, 33, 0.77, I);
			Add(EProp::Poplar, 63, 34 + 2*I, 0.76, I);
			Add(EProp::Poplar, 32 + 2*I, 73, 0.67, I);
		}
	}

	void Colour(EPlace Place, const FCandidate& C, FPlaced& P)
	{
		if (!P.bShown) return;
		if (Place == EPlace::Hurtgen)
		{
			if (P.Kind == EProp::Pine)
			{
				P.Col[0] *= 0.74; P.Col[1] *= 0.98; P.Col[2] *= 1.34;
			}
			else if (P.Kind == EProp::Deciduous || P.Kind == EProp::Bush)
			{
				const double Ochre = Beech(C.Cx,C.Cy) * (0.72 + 0.42 * Fraction(C.Cx,C.Cy,185));
				P.Col[0] *= 0.98 + 1.85 * Ochre;
				P.Col[1] *= 1.05 - 0.24 * Ochre;
				P.Col[2] *= 0.96 - 0.49 * Ochre;
			}
		}
		else if (Place == EPlace::Crossroads && C.bOrchard)
		{
			P.Col[0] *= 1.12; P.Col[1] *= 1.14;
		}
	}
}

#if !defined(TC_WORLD_CORE_ONLY) && WITH_DEV_AUTOMATION_TESTS
#include "Misc/AutomationTest.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FTCCountrysideTest, "ThreeCrossroads.Terrain.Countryside",
	EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)

bool FTCCountrysideTest::RunTest(const FString& Parameters)
{
	using namespace TCMapArt;
	using namespace TCScatterCore;
	FScatterMap Map;
	Map.W = 80; Map.H = 80;
	Map.Rows.assign(Map.H, std::string(Map.W, '.'));
	Map.Points = {{40,40}, {40,60}, {23,30}, {57,30}, {20,11}, {75,37}, {25,72}};
	Map.Spawns = {{40,6}, {69,57}, {11,57}};
	const TArray<FCellXY> Points(Map.Points.data(), (int32)Map.Points.size());
	TestTrue(TEXT("authored map"), Identify(TEXT("Three Crossroads"),80,80,false,Points) == EPlace::Crossroads);
	TestTrue(TEXT("discovery maps opt out"), Identify(TEXT("Three Crossroads"),80,80,true,Points) == EPlace::Generic);
	TestTrue(TEXT("other layouts opt out"), Identify(TEXT("Three Crossroads"),80,80,false,TArray<FCellXY>()) == EPlace::Generic);
	for (auto& Row : Map.Rows) Row[7] = 'D';
	auto Props = Candidates(Map);
	Landscape(EPlace::Crossroads,Map,Props);
	TSet<int> Occupied;
	int Orchards = 0, Wheat = 0;
	for (const FCandidate& C : Props)
	{
		const int Cell = C.Cy * Map.W + C.Cx;
		if (Occupied.Contains(Cell) || C.Cx == 7) { AddError(TEXT("occupied scenery cell or road")); return false; }
		Occupied.Add(Cell);
		Orchards += C.bOrchard;
		Wheat += C.Kind == EProp::Crop;
	}
	TestTrue(TEXT("both orchard and crop survive the exclusions"), Orchards > 0 && Wheat > 0);
	Map.Rows[12][24] = 'O';
	Map.Rows[12][25] = 'W';
	FCandidate Tree;
	Tree.Cx = 24; Tree.Cy = 12; Tree.Kind = EProp::Deciduous; Tree.bWood = true;
	Props = { Tree };
	Landscape(EPlace::Hurtgen,Map,Props);
	TestTrue(TEXT("thin river edge, same woodland anchor"), Props.size() == 1 && Props[0].bWood &&
		(Props[0].Kind != EProp::Deciduous && Props[0].Scale <= 1.3));
	const uint8 Bank[] = {'.', 'O', 'W'};
	TestTrue(TEXT("damp gradient stops at water"), Ground(EPlace::Hurtgen,1,0,Bank,3,1).B >
		Ground(EPlace::Hurtgen,0,0,Bank,3,1).B && Ground(EPlace::Hurtgen,2,0,Bank,3,1).B == 0);
	return true;
}
#endif
