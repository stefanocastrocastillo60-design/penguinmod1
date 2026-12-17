package com.penguinmod;

import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.item.Item;
import net.minecraft.item.ItemGroups;
import net.minecraft.item.SpawnEggItem;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.util.Identifier;

public class ModItems {
	public static final Item PENGUIN_FEATHER = Registry.register(Registries.ITEM,
			Identifier.of(PenguinMod.MOD_ID, "penguin_feather"), new Item(new Item.Settings()));

	public static final Item PENGUIN_SPAWN_EGG = Registry.register(Registries.ITEM,
			Identifier.of(PenguinMod.MOD_ID, "penguin_spawn_egg"),
			new SpawnEggItem(ModEntities.PENGUIN, 0x1F2430, 0xF5A623, new Item.Settings()));

	public static void register() {
		ItemGroupEvents.modifyEntriesEvent(ItemGroups.INGREDIENTS).register(e -> e.add(PENGUIN_FEATHER));
		ItemGroupEvents.modifyEntriesEvent(ItemGroups.SPAWN_EGGS).register(e -> e.add(PENGUIN_SPAWN_EGG));
	}
}
