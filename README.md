<div align="center">

<h1>ipsys</h1>

<a href="https://github.com/OpenXiRang/xrspec"><img alt="spec" src="https://img.shields.io/badge/spec-v2.0.0-4C6A92?style=flat-square"></a>
<img alt="layer" src="https://img.shields.io/badge/layer-L4-2E3440?style=flat-square">
<a href="LICENSE-MIT"><img alt="MIT" src="https://img.shields.io/badge/MIT-5E81AC?style=flat-square"></a>
<a href="LICENSE-APACHE"><img alt="Apache-2.0" src="https://img.shields.io/badge/Apache--2.0-6D8CB5?style=flat-square"></a>
<a href="LICENSE-MULAN"><img alt="MulanPSL-2.0" src="https://img.shields.io/badge/MulanPSL--2.0-8FC6D6?style=flat-square"></a>

<sub>Clock · Reset · Boot — RCU, PMU, GPIO, Pinmux, ACPI, IPMI, and VirtIO. (11 packages).</sub>

</div>

<hr>

<h3>Packages</h3>

<div align="center">
<table>
<tr><th align="center" valign="middle"><small><small>Package</small></small></th><th align="center" valign="middle"><small><small>Maturity</small></small></th><th align="center" valign="middle"><small><small>Summary</small></small></th></tr>
<tr><td align="center" valign="middle"><small><small><code>acpi</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>ACPI PM1a/GPE0 power management unit with SCI_EN gated interrupt, 24-bit PM_TMR, SLP_EN S5 poweroff, and RESET_REG.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>ainfo</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Read-only registers giving the JEDEC vendor, SoC ID, revision, hart count, RAM size and self-discovery IDs.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>gpio</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Bus-neutral GPIO with per-pin direction, atomic set/clear/toggle, open-drain, debounce, edge IRQ, and optional SDM ADC/DAC.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>ipmi</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>IPMI KCS state machine with ABORT recovery, BT registers, and optional BMC responder for App commands.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>mbox</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Doorbell interrupts, hardware spinlocks, optional message FIFO and Hsiao SECDED ECC.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>pinmux</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Pin multiplexing and pad control.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>pmu</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Multi-domain power sequencer with isolation, retention, wakeup, NMI fault aggregation and KEY write lock.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>rcu</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Gating, dividers, reset sequencing, clock failure detector and KEY write lock in one module.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>simdev</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>Unified gem5 RISC-V LupIO-SYS, TTY, TMR, PIC, RNG, and optional RTC/IPI/BLK peripheral suite.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>syscon</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>QEMU sifive,test0 finisher, scratchpad, and optional pvpanic-mmio event monitor.</small></small></td></tr>
<tr><td align="center" valign="middle"><small><small><code>virtio</code></small></small></td><td align="center" valign="middle"><small><small><code>simulated</code></small></small></td><td align="center" valign="middle"><small><small>QEMU and gem5 virtio,mmio v2 split-virtqueue transport controller with optional RegManager DMA.</small></small></td></tr>
</table>
</div>

<h3>Verify</h3>

```console
$ xirang lint <package>
$ xirang test <package>
```

<hr>

<h3>License</h3>

Licensed under [MIT](LICENSE-MIT), [Apache-2.0](LICENSE-APACHE), or [MulanPSL-2.0](LICENSE-MULAN).
