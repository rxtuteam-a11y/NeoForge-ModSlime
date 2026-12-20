package vn.modslime.serverfix;

import net.neoforged.fml.common.Mod;

/** Mod vá chỉ chạy trên server ModSlime: chỉ chứa mixin, không thêm vật phẩm/khối nào. */
@Mod(ModslimeServerFix.MOD_ID)
public class ModslimeServerFix {
    public static final String MOD_ID = "modslime_serverfix";

    public ModslimeServerFix() {
        System.out.println("[ModSlime ServerFix] Đã nạp: chống crash 'Cannot encode empty ItemStack' khi lưu mũi tên (Stand JOJO bắt mũi tên)");
    }
}
