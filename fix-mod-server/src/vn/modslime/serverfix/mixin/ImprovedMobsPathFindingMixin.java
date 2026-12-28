package vn.modslime.serverfix.mixin;

import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.state.BlockState;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * Improved Mobs: khi MoveControl.isWalkable() hỏi loại ô đường đi của Drowned (SwimNodeEvaluator),
 * NodeEvaluator không còn gắn mob (mob = null) -> PathFindingUtils.pathType gọi mob.getTarget()
 * -> NullPointerException "Ticking entity" -> server crash.
 * Vá: không có mob thì trả null (= giữ nguyên cách tính đường đi gốc của Minecraft).
 */
@Pseudo
@Mixin(targets = "io.github.flemmli97.improvedmobs.common.utils.PathFindingUtils", remap = false)
public abstract class ImprovedMobsPathFindingMixin {
    @Inject(method = "pathType", at = @At("HEAD"), cancellable = true, remap = false)
    private static void modslime$noMobNoChange(BlockGetter level, BlockState state, BlockPos pos, Mob mob,
                                               ResourceLocation[] types, CallbackInfoReturnable<ResourceLocation> cir) {
        if (mob == null) {
            cir.setReturnValue(null);
        }
    }
}
