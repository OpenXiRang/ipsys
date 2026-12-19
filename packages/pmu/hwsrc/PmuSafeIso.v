// XR-PWR-001 safe power-domain isolation/retention/switch sequencer.
module PmuSafeIso (
  input  wire clk,
  input  wire rst_n,
  input  wire pwr_req,
  output reg  pwr_on,
  output reg  iso_en,
  output reg  ret_save,
  output reg  ret_restore
);
  localparam [2:0] S_ON = 3'd0, S_ISO = 3'd1, S_RET_SAVE = 3'd2, S_OFF = 3'd3, S_PWR_UP = 3'd4, S_RET_REST = 3'd5;
  reg [2:0] st;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      st          <= S_ON;
      pwr_on      <= 1'b1;
      iso_en      <= 1'b0;
      ret_save    <= 1'b0;
      ret_restore <= 1'b0;
    end else begin
      ret_save    <= 1'b0;
      ret_restore <= 1'b0;
      case (st)
        S_ON: if (!pwr_req) begin iso_en <= 1'b1; st <= S_ISO; end
        S_ISO: begin ret_save <= 1'b1; st <= S_RET_SAVE; end
        S_RET_SAVE: begin pwr_on <= 1'b0; st <= S_OFF; end
        S_OFF: if (pwr_req) begin pwr_on <= 1'b1; st <= S_PWR_UP; end
        S_PWR_UP: begin ret_restore <= 1'b1; st <= S_RET_REST; end
        S_RET_REST: begin iso_en <= 1'b0; st <= S_ON; end
        default: begin iso_en <= 1'b1; pwr_on <= 1'b0; st <= S_OFF; end
      endcase
    end
  end

`ifdef FORMAL
  reg f_init = 1'b0;
  always @(*) begin
    if (!f_init) assume(!rst_n);
    else assume(rst_n);
  end
  always @(posedge clk) begin
    f_init <= 1'b1;
    if (f_init && rst_n) begin
      // XR-PWR-001 safety invariant: domain can NEVER be powered off without isolation clamped!
      assert(!(!pwr_on && !iso_en));
      // Retention save/restore never active simultaneously
      assert(!(ret_save && ret_restore));
    end
  end
`endif
endmodule
