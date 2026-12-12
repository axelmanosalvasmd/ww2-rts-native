## Headless World Conquest guests

Unreal discards static mesh render data in a cooked headless client, including meshes marked for CPU access. Skip the draw pass for remembered buildings and wrecks in that configuration. Keep the snapshot data, fog updates and normal damage rendering on desktop clients. The editor retains mesh buffers for geometry tests.
