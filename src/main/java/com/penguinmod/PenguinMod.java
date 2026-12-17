package com.penguinmod;

import net.fabricmc.api.ModInitializer;

public class PenguinMod implements ModInitializer {
	public static final String MOD_ID = "penguinmod";

	@Override
	public void onInitialize() {
		ModBlocks.register();
		ModItems.register();
		ModEntities.register();
		ModWorldgen.register();
	}
}
