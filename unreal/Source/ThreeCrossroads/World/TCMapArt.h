// Two authored landscapes. Only the loose scenery and the ground material read this plan.
// Coordinates are cell indices in the original start, with two metres per cell.
#pragma once

#include "World/TCScatter.h"

namespace TCMapArt
{
	enum class EPlace : uint8_t { Generic, Crossroads, Hurtgen };

#ifndef TC_WORLD_CORE_ONLY
	// The start carries a display name, not the lobby catalogue key. Match the
	// public objective layout as well, so a renamed custom map keeps its own scenery.
	template<typename Point>
	EPlace Identify(const FString& Name, int W, int H, bool bWorld, const TArray<Point>& Points)
	{
		if (bWorld) return EPlace::Generic;
		auto Matches = [&Points](std::initializer_list<TCScatterCore::FCellXY> Expected)
		{
			if (Points.Num() != static_cast<int>(Expected.size())) return false;
			int I = 0;
			for (auto P : Expected)
			{
				if (Points[I].X != P.X || Points[I].Y != P.Y) return false;
				++I;
			}
			return true;
		};
		if (W == 80 && H == 80 && Name == TEXT("Three Crossroads") &&
			Matches({{40,40}, {40,60}, {23,30}, {57,30}, {20,11}, {75,37}, {25,72}})) return EPlace::Crossroads;
		if (W == 110 && H == 100 && Name == TEXT("Hurtgen Forest") &&
			Matches({{46,49}, {63,50}, {26,40}, {83,59}, {16,16}, {93,83}, {57,16}, {52,83}})) return EPlace::Hurtgen;
		return EPlace::Generic;
	}
#endif

	// One bilinear texel per cell, shared by High and Low. The relief material
	// interprets the channels according to Place. Alpha is paving on both maps.
	struct FSurface
	{
		float R = 0, G = 0, B = 0, Paving = 0;
	};
	FSurface Ground(EPlace Place, int X, int Y, const uint8_t* Cells, int W, int H);
	void Landscape(EPlace Place, const TCScatterCore::FScatterMap& Map, std::vector<TCScatterCore::FCandidate>& Props);
	void Colour(EPlace Place, const TCScatterCore::FCandidate& C, TCScatterCore::FPlaced& P);
}
