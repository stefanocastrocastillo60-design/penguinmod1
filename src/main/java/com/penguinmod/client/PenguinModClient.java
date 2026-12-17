package com.penguinmod.client;

import com.penguinmod.ModEntities;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;

public class PenguinModClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		EntityModelLayerRegistry.registerModelLayer(ModModelLayers.PENGUIN, PenguinModel::getTexturedModelData);
		EntityRendererRegistry.register(ModEntities.PENGUIN, PenguinRenderer::new);
	}
}
