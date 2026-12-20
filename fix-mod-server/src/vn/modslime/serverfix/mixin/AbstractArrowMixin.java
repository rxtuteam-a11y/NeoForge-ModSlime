package vn.modslime.serverfix.mixin;

import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * JOJO Heaven's Arrow: Stand (ReflexGuard) bắt mũi tên rồi gọi saveWithoutId() trên mũi tên đó.
 * Một số mũi tên có "pickupItemStack" rỗng -> ItemStack.save() ném
 * IllegalStateException("Cannot encode empty ItemStack") ngay trong tick -> server crash.
 * Vá: trước khi lưu, nếu vật phẩm nhặt lại của mũi tên rỗng thì thay bằng vật phẩm mặc định
 * (mũi tên thường). Mũi tên bình thường không bị ảnh hưởng.
 */
@Mixin(value = AbstractArrow.class, remap = false)
public abstract class AbstractArrowMixin {
    @Shadow(remap = false) private ItemStack pickupItemStack;

    @Shadow(remap = false) protected abstract ItemStack getDefaultPickupItem();

    @Inject(method = "addAdditionalSaveData", at = @At("HEAD"), remap = false)
    private void modslime$neverSaveEmptyPickup(CompoundTag tag, CallbackInfo ci) {
        if (this.pickupItemStack == null || this.pickupItemStack.isEmpty()) {
            ItemStack fallback = ItemStack.EMPTY;
            try {
                fallback = this.getDefaultPickupItem();
            } catch (RuntimeException ignored) {
            }
            this.pickupItemStack = (fallback == null || fallback.isEmpty()) ? new ItemStack(Items.ARROW) : fallback.copy();
        }
    }
}
