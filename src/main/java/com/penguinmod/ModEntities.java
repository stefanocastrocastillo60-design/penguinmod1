package com.penguinmod;

import com.penguinmod.entity.PenguinEntity;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.SpawnGroup;
import net.minecraft.entity.SpawnLocationTypes;
import net.minecraft.entity.SpawnRestriction;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.util.Identifier;
import net.minecraft.world.Heightmap;

public class ModEntities {
	public static final EntityType<PenguinEntity> PENGUIN = Registry.register(Registries.ENTITY_TYPE,
			Identifier.of(PenguinMod.MOD_ID, "penguin"),
			EntityType.Builder.create(PenguinEntity::new, SpawnGroup.CREATURE)
					.dimensions(0.6f, 0.95f)
					.eyeHeight(0.8f)
					.maxTrackingRange(10)
					.build("penguin"));

	public static void register() {
		FabricDefaultAttributeRegistry.register(PENGUIN, PenguinEntity.createPenguinAttributes());
		SpawnRestriction.register(PENGUIN, SpawnLocationTypes.ON_GROUND,
				Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, PenguinEntity::canSpawn);
	}
}
