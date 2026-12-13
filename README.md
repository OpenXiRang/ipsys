# ipsys

OpenXiRang `L4` 平台系统控制、引脚复用、通信邮箱与仿真设备域工作区，收敛 11 个独立可寻址逻辑包（并保留吸收变体的完整 Git 历史）：

- `rcu`：复位与时钟控制单元
- `pmu`：电源管理单元
- `syscon`：系统控制与电源复位寄存器块（吸收 `sysrst` 变体历史）
- `acpi`：ACPI 电源与事件控制块
- `ipmi`：基板管理接口控制器
- `gpio`：通用输入输出与混配模拟焊盘控制器
- `pinmux`：引脚复用与写锁控制器
- `ainfo`：平台自发现架构信息寄存器块
- `mbox`：核间通信邮箱（吸收 `ivshmem` 变体历史）
- `virtio`：VirtIO MMIO 虚拟化设备控制器
- `simdev`：统一仿真平台设备套件（以 `lupio` 为主干，吸收 `htif`、`fwcfg` 变体历史）
