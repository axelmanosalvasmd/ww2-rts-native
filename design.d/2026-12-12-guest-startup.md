## Guest startup on Unreal 5.9

The editor can start its Model Context Protocol server on localhost port 8000 even in game mode. The Windows and Mac launchers pass a per-process override for `bAutoStartServer` when running the editor with `-game -TCGuest`. Keep the plugin available to its dependencies and leave the user’s editor settings intact. The game joins through the host’s private invite and has no use for this listener.

On loiko-linux with Unreal 5.9 Preview 1 and seed 3936341, two source guests without the Rust library joined the packaged host in a new Huge World Conquest campaign. The three clients occupied seats 0, 1 and 2, accepted 164 updates each, issued movement orders and returned to the lobby. Neither guest tried to start the editor listener. The run used a single computer with one rendered host and two headless guests. This leaves native Windows and macOS launches and a mixed-platform match to verify.
