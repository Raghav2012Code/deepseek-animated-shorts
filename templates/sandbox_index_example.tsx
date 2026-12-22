// Sandbox entry for the look pass: renders only one sandbox copy of a short
// (for example src/videos/bridge_world, an isolated copy of the bridge short).
// Copy this file to src/sandboxes/<name>/index.tsx and change the import path
// below to the sandbox folder you want to render. The main entry stays untouched.
import React from "react";
import { Composition, registerRoot } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "../../videos/bridge_world/Bridge";

const Root: React.FC = () => <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />;
registerRoot(Root);
