package vn.modslime.serverfix.mixin;

import net.minecraft.world.entity.Mob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Improved Mobs: Utils.canBreakBlocks(null) -> NullPointerException. Vá: không có mob thì không phá khối. */
@Pseudo
@Mixin(targets = "io.github.flemmli97.improvedmobs.common.utils.Utils", remap = false)
public abstract class ImprovedMobsUtilsMixin {
    @Inject(method = "canBreakBlocks", at = @At("HEAD"), cancellable = true, remap = false)
    private static void modslime$nullMobCannotBreak(Mob mob, CallbackInfoReturnable<Boolean> cir) {
        if (mob == null) {
            cir.setReturnValue(false);
        }
    }
}
