# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start ALU test")

    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)

    # 1. Suma: A = 4, B = 3 -> 7 (M=0, S=00 -> uio_in=0)
    dut.ui_in.value = (3 << 4) | 4
    dut.uio_in.value = 0
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) == 7

    # 2. Resta: A = 9, B = 4 -> 5 (M=0, S=01 -> uio_in=1)
    dut.ui_in.value = (4 << 4) | 9
    dut.uio_in.value = 1
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) == 5

    # 3. Multiplicacion: A = 4, B = 3 -> 12 (M=0, S=10 -> uio_in=2)
    dut.ui_in.value = (3 << 4) | 4
    dut.uio_in.value = 2
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) == 12

    # 4. Division: A[1:0] = 3, B[1:0] = 2 -> q=1 (bits 1:0), r=1 (bits 5:4) -> 0x11 = 17 (M=0, S=11 -> uio_in=3)
    dut.ui_in.value = (2 << 4) | 3
    dut.uio_in.value = 3
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) == 0x11

    # 5. AND: A = 0b1100 (12), B = 0b1010 (10) -> 0b1000 (8) (M=1, S=00 -> uio_in=4)
    dut.ui_in.value = (10 << 4) | 12
    dut.uio_in.value = 4
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) == 8
