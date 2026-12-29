#!/usr/bin/env python3
"""The local physical view of the Linux-Node, Nexus-Physical-02 (../method.md: the node as a system-of-interest in turn).

    python3 Nexus-Physical-02-Local-View.py      # -> ../renders/Nexus-Physical-02-Local-View.svg
    python3 ../../tools/check-drawings.py        # fails if the SVG is not what this script writes

Same conventions as Nexus-Physical-01-Local-View.py, whose helpers it loads. The board facts come from the FRDM-IMX91S
schematic SCH-95020 rev B (vendor design files, not committed): CAN on header J7 pins 8 and 10 from a TJA1051T/3,
termination R139 + R144 through JP1, boot source on SW1[4:1]. Edit this script, never the SVG.
"""
import importlib.util, os, sys
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('stm32_view', os.path.join(HERE, 'Nexus-Physical-01-Local-View.py'))
N = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(N)
element, flow, write, header, neighbour, group, key = N.element, N.flow, N.write, N.header, N.neighbour, N.group, N.key
MONO = N.MONO
N.H = 1250  # taller than the RT-Node's: a second and a third row of programs

OUT = os.path.join(HERE, '..', 'renders', 'Nexus-Physical-02-Local-View.svg')


def build():
    o = []
    header(o, 'Nexus-Physical-02 · Linux-Node · Local View',
           'The Linux-Node as a system-of-interest: its elements, hardware and software, and the connections between them · '
           'requirements are allocated to these elements, never to the repositories that implement the software ones',
           f'ID scheme <tspan font-family="{MONO}" font-weight="700">Nexus-Physical-02-NN</tspan> · numbers in brackets are BOM items · '
           'board facts from the FRDM-IMX91S schematic SCH-95020 rev B')
    o += ['<rect x="232" y="104" width="1146" height="920" rx="8" fill="none" stroke="#9ca3af" stroke-width="1" stroke-dasharray="2 3"/>',
          '<text x="240" y="118" font-size="9" font-weight="700" fill="#9ca3af" letter-spacing="1">NEXUS-PHYSICAL-02 · LINUX-NODE - BOUNDARY</text>']

    o += neighbour(30, 140, 170, 70, 'Vehicle CAN bus', 'Nexus-Physical-04')
    o += neighbour(30, 222, 170, 70, 'Bench PC', 'enabling system, console')
    o += neighbour(30, 1064, 260, 70, 'Power supply and distribution', 'Nexus-Physical-05')

    o += element('Nexus-Physical-02-01', 'FRDM board', 1, 260, 140, 740, 120, [
        'FRDM-IMX91S (1.1)', 'TJA1051T/3, header J7: pin 8 CAN_H, pin 10 CAN_L', 'Termination R139 + R144 through JP1'], [
        'Boot switch SW1 = 0011: SD card', 'USB-C J1: 5 V in, no power delivery', 'USB-C J11: UART console'])
    o += element('Nexus-Physical-02-02', 'SD card', 1, 1060, 140, 280, 110, [
        'microSD (5.3)', 'Holds the Linux image'])

    group(o, 260, 380, 1100, 625, 'SOFTWARE ELEMENTS · ON THE SD CARD, RUN BY THE I.MX 91', 'Nexus-Physical-02')
    o += element('Nexus-Physical-02-03', 'Linux image', 1, 275, 395, 1070, 105, [
        'BSP, kernel and device tree, root file system', 'Boots to a login prompt'], [
        'SocketCAN on the FlexCAN controller, candump', 'Carries each released application at its tag'])
    o += element('Nexus-Physical-02-04', 'Vehicle gateway', 1, 275, 560, 340, 135, [
        'Speaks Cyphal for the Linux-Node', 'Phase 1: the heartbeats and the test messages', 'Phase 2: carries the vehicle messages', 'between the bus and the broker'])
    o += element('Nexus-Physical-02-05', 'Flashing client', 1, 640, 560, 340, 135, [
        'Cyphal file server for the bootloader', 'Logs each download', 'Also runs on the bench PC'])
    o += element('Nexus-Physical-02-06', 'Test applications', 1, 1005, 560, 340, 135, [
        'Two throwaway programs', 'Each prints its name and version'])
    for i, (nn, name, lines) in enumerate([
            ('07', 'Motion manager', ['Chooses the source', 'Times out each source', 'Sends one motion request']),
            ('08', 'Recorder', ['Each message to a file', 'MCAP, on the SD card']),
            ('09', 'Odometry', ['Speed and angle', 'into a position']),
            ('10', 'Supervisor', ['Health of the programs', 'Powers Linux off']),
            ('11', 'Remote gateway', ['MQTT to Zenoh, with TLS', 'Passes chosen messages'])]):
        o += element(f'Nexus-Physical-02-{nn}', name, 2, 275 + 217 * i, 755, 202, 115, lines)
    o += element('Nexus-Physical-02-12', 'Gamepad gateway', 2, 1143, 890, 202, 100, ['Optional, after the others', 'Sticks into requests'])

    FL = flow
    o += FL('M200,175 L258,175', 'i', start=True, size=8, anchor='start', labels=[(204, 167, 'CAN · J7')])
    o += FL('M200,250 L258,250', 'i', start=True, size=8, anchor='start', labels=[(204, 242, 'console · J11')])
    o += FL('M160,1062 L160,1034 L245,1034 L245,282 L300,282 L300,262', 'e', size=8, anchor='start', labels=[(166, 1054, '5 V · J1')])
    o += FL('M1058,195 L1002,195', 'p', size=8, labels=[(1030, 187, 'boot')])
    o += FL('M1200,378 L1200,252', 'p', start=True, size=8, anchor='start', labels=[(1206, 320, 'stored on')])
    o += FL('M630,262 L630,393', 'i', size=8, anchor='start', labels=[(636, 330, 'runs')])
    for x in (445, 810, 1175):
        o += FL(f'M{x},502 L{x},558', 'p', size=8)
    o.append('<text x="451" y="534" font-size="8" fill="#c2410c">carried at release tags</text>')

    # the broker, a part of the image: one line that each program of Phase 2 hangs on
    o += FL('M445,697 L445,726', 'i', start=True, dashed=True)
    o.append('<line x1="300" y1="726" x2="1330" y2="726" stroke="#6b7280" stroke-width="2"/>')
    o.append('<text x="640" y="718" font-size="9" font-weight="700" fill="#374151">MQTT · through the Mosquitto broker of the Linux image (02-03) · Phase 2</text>')
    for i in range(5):
        o += FL(f'M{376 + 217 * i},726 L{376 + 217 * i},753', 'i', start=True, dashed=True)
    o += FL('M1135,728 L1135,940 L1141,940', 'i', start=True, dashed=True)
    o += neighbour(1440, 905, 170, 70, 'Gamepad', 'optional')
    o += FL('M1438,940 L1347,940', 'i', dashed=True, size=8, labels=[(1408, 932, 'Bluetooth LE')])
    o += neighbour(1440, 777, 170, 70, 'Remote station', 'laptop over Wi-Fi')
    o += FL('M1347,812 L1438,812', 'i', start=True, dashed=True, size=8, labels=[(1408, 804, 'Zenoh · TLS')])

    key(o, 1170, 'Nexus-Physical-02', 'first phase the element exists in (phases.md) · dashed connections come with Phase 2')
    o += ['</g>', '</svg>']
    return '\n'.join(o) + '\n'


if __name__ == '__main__':
    write(sys.argv[1] if len(sys.argv) > 1 else OUT, build())
