package com.penguinmod;

import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.block.AbstractBlock;
import net.minecraft.block.Block;
import net.minecraft.block.Blocks;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.item.ItemGroups;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.util.Identifier;

public class ModBlocks {
	public static final Block GLACIAL_ICE = register("glacial_ice",
			new Block(AbstractBlock.Settings.copy(Blocks.PACKED_ICE)));
	public static final Block ICE_BRICKS = register("ice_bricks",
			new Block(AbstractBlock.Settings.copy(Blocks.PACKED_ICE).strength(1.5f, 6.0f)));

	private static Block register(String name, Block block) {
		Identifier id = Identifier.of(PenguinMod.MOD_ID, name);
		Registry.register(Registries.ITEM, id, new BlockItem(block, new Item.Settings()));
		return Registry.register(Registries.BLOCK, id, block);
	}

	public static void register() {
		ItemGroupEvents.modifyEntriesEvent(ItemGroups.BUILDING_BLOCKS).register(entries -> {
			entries.add(GLACIAL_ICE);
			entries.add(ICE_BRICKS);
		});
	}
}
