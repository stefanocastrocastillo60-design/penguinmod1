package com.penguinmod.client;

import com.penguinmod.PenguinMod;
import com.penguinmod.entity.PenguinEntity;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.MobEntityRenderer;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

public class PenguinRenderer extends MobEntityRenderer<PenguinEntity, PenguinModel> {
	private static final Identifier TEXTURE =
			Identifier.of(PenguinMod.MOD_ID, "textures/entity/penguin.png");

	public PenguinRenderer(EntityRendererFactory.Context ctx) {
		super(ctx, new PenguinModel(ctx.getPart(ModModelLayers.PENGUIN)), 0.4f);
	}

	@Override
	public Identifier getTexture(PenguinEntity entity) {
		return TEXTURE;
	}

	@Override
	protected void scale(PenguinEntity entity, MatrixStack matrices, float amount) {
		if (entity.isBaby()) {
			matrices.scale(0.5f, 0.5f, 0.5f);
		}
	}
}
