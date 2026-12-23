# eLab SmartConnect — HUB75 interface schematic
**Proposed Revision A — engineering review, not fabrication-ready**

This KiCad schematic documents a new circuit-level design based on the verified GPIO map and observed hardware. It does NOT claim to reproduce the original perfboard netlist. The original photograph shows two SN74ALS241AN buffers. Their exact pin routing was not confirmed. The reference buffer symbol follows TI SDAS153E for the related ALS241C / AS241A family; verify the exact AN component documentation and its timing, supply and logic-level compatibility before procurement or physical construction.

## Files
- eLab_SmartConnect_Schematic.kicad_pro: open the project in KiCad 10.
- eLab_SmartConnect_Schematic.kicad_sch: editable schematic.
- eLab.kicad_sym, sym-lib-table, fp-lib-table: local library and footprint references. Keep these with the project.
- eLab_SmartConnect_Schematic.pdf / .png / .svg: exports for documentation.
- eLab_SmartConnect_Schematic.xml: exported KiCad netlist.
- expected_connections.csv: proposed net-to-pin list.
- BOM_proposed.csv: preliminary component list.
- ERC_Report.rpt: KiCad electrical-rule result.
- generate_schematic.py: regeneration script (creates schematic and symbol library; rerunning will change UUIDs).

## Design intent
13 GPIO signals go through two noninverting 8-channel buffers. U1 handles six RGB signals and A/B; U2 handles C/D, CLK, LAT, OE. On both buffers pin 1 is active-low enable, pin 19 active-high enable, pin 20 VCC, pin 10 GND. Unused U2 inputs are tied low and outputs intentionally unconnected. The 64x32 photographed panel labels pin 8 GND (not E); verify the actual connector before connecting. The proposed bulk and bypass capacitors are not claimed to match original values. Proposed OE pull-up is to the module 3.3 V reference, not 5 V; it is not guaranteed to blank through all power-sequencing conditions.

Do not power panels through USB or this logic-board connector. Panel power remains on its verified rated separate harness with common reference ground. Check board's 5 V input suitability and avoid simultaneous USB/external supply; GPIO20 is native USB D+ and HUB75 latch.

## Validation
KiCad 10.0.8 ERC completed with zero errors and zero warnings with the included project library tables and installed standard KiCad footprint libraries. All 79 expected net/pin pairs matched the exported netlist; only three intentionally unused U2 output pins have unconnected nets. This checks schematic connectivity, not electrical performance or safety. No SPICE simulation, PCB layout, fabrication or physical testing was performed on Revision A. A1 uses LOGICAL GPIO numbers, not actual footprint pad numbers; its footprint is intentionally unassigned. J1 and passive footprints also require selection. Before layout, verify the original circuit with powered-off continuity measurements (including both buffer enables and power pins), confirm exact panel pinout and controller module header geometry, verify timing and logic thresholds, and select connectors/footprints and power design.

## References
- TI SDAS153E, Octal Buffers/Drivers with 3-State Outputs (related SN74ALS241C and SN74AS241A): https://www.ti.com/lit/ds/symlink/sn74als241c.pdf
- HUB75 connector example: https://www.kmtekled.com/uploads/file/20250708/f04-fs-serie%28-plastic-module-%29specs.pdf
- Existing project boot log and photos: verified GPIO assignments and the panel labels. The actual panel has no E assignment.
