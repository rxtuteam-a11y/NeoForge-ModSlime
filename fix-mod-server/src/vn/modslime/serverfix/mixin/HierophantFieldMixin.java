package vn.modslime.serverfix.mixin;

import java.util.List;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * JOJO Heaven's Arrow: bẫy "Field" của Stand Hierophant Green gọi random.nextInt(strings.size())
 * khi chưa có sợi dây nào -> IllegalArgumentException "Bound must be positive" làm crash server.
 * Vá: chưa có sợi dây thì bỏ qua lần phun ngọc lục bảo đó.
 */
@Pseudo
@Mixin(targets = "org.gumel.jojoha.stand.hierophant.HierophantTraps$Field", remap = false)
public abstract class HierophantFieldMixin {
    @Shadow @Final private List<Vec3[]> strings;

    @Inject(method = "erupt", at = @At("HEAD"), cancellable = true, remap = false)
    private void modslime$skipEmptyField(Player player, Vec3 at, CallbackInfo ci) {
        if (this.strings == null || this.strings.isEmpty()) {
            ci.cancel();
        }
    }
}
