package com.penguinmod.client;

import com.penguinmod.PenguinMod;
import net.minecraft.client.render.entity.model.EntityModelLayer;
import net.minecraft.util.Identifier;

public class ModModelLayers {
	public static final EntityModelLayer PENGUIN =
			new EntityModelLayer(Identifier.of(PenguinMod.MOD_ID, "penguin"), "main");
}
