<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->
## How it works

This design implements a 4-bit combinational Arithmetic Logic Unit (ALU) inside `tt_um_alu_top`.

* **Data inputs (`ui_in`):** `ui_in[3:0]` provides operand `A` (4 bits) and `ui_in[7:4]` provides operand `B` (4 bits).
* **Operation selection (`uio_in`):** `uio_in[1:0]` selects the operation (`S[1:0]`) and `uio_in[2]` selects the mode (`M`): arithmetic (`M = 0`) or logic (`M = 1`).
* **Arithmetic unit (`M = 0`):**
  * `S = 00`: 4-bit addition (`A + B`), output on `uo_out[3:0]` and carry-out flag on `uio_out[4]`.
  * `S = 01`: 4-bit subtraction (`A - B`), output on `uo_out[3:0]` and borrow-out flag on `uio_out[5]`.
  * `S = 10`: 4x4-bit multiplication (`A * B`), 8-bit product on `uo_out[7:0]`.
  * `S = 11`: 2-bit division (`A[1:0] / B[1:0]`), quotient on `uo_out[1:0]`, remainder on `uo_out[7:6]`, and division-by-zero error flag on `uio_out[6]`.
* **Logic unit (`M = 1`):**
  * `S = 00`: Bitwise `AND` (`A & B`) on `uo_out[3:0]`.
  * `S = 01`: Bitwise `OR` (`A | B`) on `uo_out[3:0]`.
  * `S = 10`: Bitwise `NAND` (`~(A & B)`) on `uo_out[3:0]`.
  * `S = 11`: Bitwise `NOR` (`~(A | B)`) on `uo_out[3:0]`.
* **Clock and reset:** The ALU logic is combinational; `clk`, `rst_n`, and `ena` are connected for Tiny Tapeout top-level compatibility.

## How to test

1. Apply 4-bit operands `A` on `ui_in[3:0]` and `B` on `ui_in[7:4]`.
2. Set mode bit `uio_in[2]` (`M`) and select bits `uio_in[1:0]` (`S[1:0]`) for the desired operation.
3. Read the 8-bit result on `uo_out[7:0]` and check status flags on `uio_out[6:4]` (`cout`, `bout`, and divide-by-zero `err`).
4. Verify edge cases such as overflow/carry in addition, borrow in subtraction, maximum product (`15 * 15 = 225`), and division when `B[1:0] == 2'b00` (`err = 1`).

## External hardware

No external hardware is required; inputs and outputs can be driven and observed directly through Tiny Tapeout switches, LEDs, or a microcontroller/FPGA test rig.
