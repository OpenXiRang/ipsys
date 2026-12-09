"""Sysrst behavioral testbench: short glitch rejected, sustained combo trips reset and IRQ."""
import json
import pathlib
import sys

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
out.mkdir(parents=True, exist_ok=True)
cfg = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
label = cfg.get("label", "")
k = cfg.get("knobs") or {}
nc = int(k.get("combos", 4))
ab = bool(k.get("autoBlock", True))

(out / f"Sysrst{label}Tb.bsv").write_text(f'''package Sysrst{label}Tb;

import ConfigReg::*;
import RegIf::*;
import Sysrst::*;

(* synthesize *)
module mkSysrst{label}Tb(Empty);
  SysrstIfc#(8, 32, {nc}) dut <- mkSysrst(SysrstCfg {{ autoBlock: {str(ab).title()} }});
  Reg#(Bit#(8)) step <- mkConfigReg(0);
  Reg#(Bool) bad <- mkConfigReg(False);
  Reg#(Bool) irqObs <- mkConfigReg(False);
  Reg#(Bit#(16)) wdCyc <- mkConfigReg(0);

  rule watchdog;
    wdCyc <= wdCyc + 1;
    if (wdCyc > 500) begin $display("FAIL TIMEOUT SysrstTb"); $finish(1); end
  endrule

  rule obs_irq;
    irqObs <= dut.irq;
  endrule

  rule run;
    Bool failNow = False;
    case (step)
      0: noAction;
      1: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h00, write: True, wdata: 32'h3, wstrb: 4'hF }});
      end
      2: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h04, write: True, wdata: 32'h0000_0005, wstrb: 4'hF }}); // mask=0x5
      end
      3: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h08, write: True, wdata: 32'd4, wstrb: 4'hF }}); // th=4
      end
      4: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h0C, write: True, wdata: 32'h0000_0005, wstrb: 4'hF }}); // short glitch start
      end
      6: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h0C, write: True, wdata: 32'd0, wstrb: 4'hF }}); // drop before th=4
      end
      8: begin
        let st <- dut.regs.access(RegReq {{ addr: 8'h14, write: False, wdata: 0, wstrb: 4'hF }});
        if (st.rdata[0] != 1'b0 || irqObs) begin $display("FAIL glitch tripped st=%08h", st.rdata); failNow = True; end
      end
      9: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h0C, write: True, wdata: 32'h0000_0007, wstrb: 4'hF }}); // sustained combo
      end
      15: begin
        let st <- dut.regs.access(RegReq {{ addr: 8'h14, write: False, wdata: 0, wstrb: 4'hF }});
        if (st.rdata[1:0] != 2'b11 || !irqObs) begin $display("FAIL sustained st=%08h irq=%b", st.rdata, irqObs); failNow = True; end
      end
      16: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h0C, write: True, wdata: 32'd0, wstrb: 4'hF }});
      end
      17: begin
        let _ <- dut.regs.access(RegReq {{ addr: 8'h10, write: True, wdata: 32'h1, wstrb: 4'hF }}); // clear
      end
      20: begin
        let st <- dut.regs.access(RegReq {{ addr: 8'h14, write: False, wdata: 0, wstrb: 4'hF }});
        if (st.rdata[0] != 1'b0 || irqObs) begin $display("FAIL clear st=%08h", st.rdata); failNow = True; end
      end
      default: if (step >= 22) begin
        if (bad || failNow) $finish(1);
        else begin $display("PASS SysrstTb"); $finish(0); end
      end
    endcase
    if (failNow) bad <= True;
    step <= step + 1;
  endrule
endmodule

endpackage
''', encoding="utf-8", newline="\n")
