package com.penguinmod.client;

import com.penguinmod.entity.PenguinEntity;
import net.minecraft.client.model.*;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.entity.model.EntityModel;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.math.MathHelper;

public class PenguinModel extends EntityModel<PenguinEntity> {
	private final ModelPart root;
	private final ModelPart body;
	private final ModelPart head;
	private final ModelPart leftFlipper;
	private final ModelPart rightFlipper;
	private final ModelPart leftFoot;
	private final ModelPart rightFoot;

	public PenguinModel(ModelPart root) {
		super(RenderLayer::getEntityCutoutNoCull);
		this.root = root;
		this.body = root.getChild("body");
		this.head = body.getChild("head");
		this.leftFlipper = body.getChild("left_flipper");
		this.rightFlipper = body.getChild("right_flipper");
		this.leftFoot = root.getChild("left_foot");
		this.rightFoot = root.getChild("right_foot");
	}

	public static TexturedModelData getTexturedModelData() {
		ModelData data = new ModelData();
		ModelPartData rootData = data.getRoot();

		ModelPartData body = rootData.addChild("body",
				ModelPartBuilder.create().uv(0, 0).cuboid(-4, -12, -3, 8, 12, 6),
				ModelTransform.pivot(0, 21, 0));

		ModelPartData head = body.addChild("head",
				ModelPartBuilder.create().uv(0, 18).cuboid(-3, -6, -3, 6, 6, 6),
				ModelTransform.pivot(0, -12, 0));
		head.addChild("beak",
				ModelPartBuilder.create().uv(24, 18).cuboid(-1, -3, -6, 2, 2, 3),
				ModelTransform.NONE);

		body.addChild("left_flipper",
				ModelPartBuilder.create().uv(32, 0).cuboid(0, 0, -2, 1, 8, 4),
				ModelTransform.pivot(4, -11, 0));
		body.addChild("right_flipper",
				ModelPartBuilder.create().uv(44, 0).cuboid(-1, 0, -2, 1, 8, 4),
				ModelTransform.pivot(-4, -11, 0));

		rootData.addChild("left_foot",
				ModelPartBuilder.create().uv(0, 30).cuboid(-1.5f, 0, -3, 3, 1, 4),
				ModelTransform.pivot(2, 23, 0));
		rootData.addChild("right_foot",
				ModelPartBuilder.create().uv(16, 30).cuboid(-1.5f, 0, -3, 3, 1, 4),
				ModelTransform.pivot(-2, 23, 0));

		return TexturedModelData.of(data, 64, 64);
	}

	@Override
	public void setAngles(PenguinEntity entity, float limbAngle, float limbDistance,
			float animationProgress, float headYaw, float headPitch) {
		this.head.yaw = headYaw * ((float) Math.PI / 180f);
		this.head.pitch = headPitch * ((float) Math.PI / 180f);

		float swing = MathHelper.cos(limbAngle * 0.6662f);
		this.leftFoot.pitch = swing * 1.4f * limbDistance;
		this.rightFoot.pitch = -swing * 1.4f * limbDistance;

		// Andar de pingüino: el cuerpo se balancea de lado a lado.
		this.body.roll = swing * 0.18f * limbDistance;

		this.leftFlipper.roll = -0.12f - swing * 0.25f * limbDistance;
		this.rightFlipper.roll = 0.12f - swing * 0.25f * limbDistance;

		if (entity.isTouchingWater()) {
			float flap = MathHelper.sin(animationProgress * 0.6f) * 0.5f;
			this.leftFlipper.roll = -0.4f - flap;
			this.rightFlipper.roll = 0.4f + flap;
		}
	}

	@Override
	public void render(MatrixStack matrices, VertexConsumer vertices, int light, int overlay, int color) {
		this.root.render(matrices, vertices, light, overlay, color);
	}
}
