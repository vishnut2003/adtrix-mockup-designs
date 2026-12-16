"""Product catalogue (18 products). Specs are representative, brand-neutral
placeholders for the client to confirm against the models they actually stock."""

PRODUCTS = []


def add(**kw):
    PRODUCTS.append(kw)


# ---------------------------------------------------------------- CCTV cameras
CAM = {
    2: dict(res="1920 × 1080", ir="30 m", lens="2.8 / 3.6 mm", style="Bullet & Dome", use="Homes, shops and small offices"),
    4: dict(res="2560 × 1440", ir="30 m", lens="2.8 / 4 mm", style="Bullet & Dome", use="Offices, showrooms and societies"),
    5: dict(res="2592 × 1944", ir="40 m", lens="2.8 / 4 mm", style="Bullet, Dome & Turret", use="Warehouses, schools and parking areas"),
    6: dict(res="3072 × 2048", ir="50 m", lens="4 / 6 mm", style="Bullet & Turret", use="Large premises and wide outdoor areas"),
    8: dict(res="3840 × 2160 (4K)", ir="60 m", lens="4 / 6 mm & motorised", style="Bullet, Dome & PTZ", use="Banks, factories, campuses and city projects"),
}
for mp, c in CAM.items():
    add(slug=f"cctv-{mp}mp", cat="cctv", badge=f"{mp} MP",
        name=f"{mp} MP IP Network Camera",
        tagline=f"{c['res'].split(' (')[0]} resolution network camera for {c['use'].lower()}.",
        chips=[f"{mp} MP", f"IR {c['ir']}", "PoE"],
        desc=f"A {mp} megapixel network camera with H.265+ compression, smart IR night vision and PoE power. Available in {c['style'].lower()} styles, it delivers {'crisp detail' if mp < 6 else 'exceptional detail across wide areas'} for {c['use'].lower()}, with live viewing on mobile.",
        specs=[("Image sensor", f"{mp} MP progressive scan CMOS"), ("Max resolution", c["res"]), ("Lens", c["lens"]),
               ("Night vision", f"Smart IR up to {c['ir']}"), ("Compression", "H.265+ / H.265 / H.264"),
               ("Power", "PoE (802.3af) / 12V DC"), ("Weather protection", "IP67 (outdoor models)"),
               ("Smart features", "Motion, line-crossing & intrusion detection"), ("Styles", c["style"])],
        features=["Clear day and night images", "Low bandwidth & storage with H.265+", "Single-cable PoE installation", "Mobile viewing & alerts"],
        apps=[u.strip() for u in c["use"].replace(" and ", ", ").split(",")])

# ---------------------------------------------------------------- NVRs
NVR = {4: ("1 SATA", "Up to 8 TB", "1", "Homes and small shops"),
       8: ("1 SATA", "Up to 10 TB", "1", "Offices and showrooms"),
       16: ("2 SATA", "Up to 20 TB", "1", "Schools, societies and mid-size offices"),
       32: ("4 SATA", "Up to 40 TB", "2", "Factories, hospitals and campuses"),
       64: ("8 SATA", "Up to 80 TB", "2", "Large campuses and multi-building sites"),
       128: ("16 SATA", "Up to 160 TB", "4", "Enterprise and city surveillance projects")}
for ch, (bays, cap, lan, use) in NVR.items():
    add(slug=f"nvr-{ch}ch", cat="nvr", badge=f"{ch} CH",
        name=f"{ch} Channel Network Video Recorder",
        tagline=f"Records up to {ch} IP cameras, sized for {use.lower()}.",
        chips=[f"{ch} CH", bays.replace(" SATA", " HDD bay" + ("s" if bays != "1 SATA" else "")), "4K output"],
        desc=f"A {ch}-channel NVR that records up to {ch} IP cameras in up to 4K resolution, with {bays.split()[0]} hard-disk {'bay' if bays.startswith('1 ') else 'bays'} for long retention. Smart search, mobile app access and remote playback make finding footage quick and easy.",
        specs=[("IP camera inputs", f"Up to {ch} channels"), ("Recording resolution", "Up to 8 MP (4K)"),
               ("Compression", "H.265+ / H.265 / H.264"), ("Storage", f"{bays} bays, {cap[0].lower() + cap[1:]}"),
               ("Video output", "HDMI (4K) + VGA"), ("Network", f"{lan} × Gigabit Ethernet"),
               ("PoE ports", "Built-in PoE on 4/8/16 CH models" if ch <= 16 else "Via external PoE switch"),
               ("Remote access", "Mobile app, web browser & CMS"), ("Playback", "Smart search & synchronous playback")],
        features=["Records in up to 4K", "Smart event search", "Remote viewing on mobile", "Supports RAID on larger models" if ch >= 32 else "Simple plug-and-play setup"],
        apps=[u.strip() for u in use.replace(" and ", ", ").split(",")])

# ---------------------------------------------------------------- Switches
for ports in (4, 8, 16, 24):
    budget = {4: "60 W", 8: "120 W", 16: "230 W", 24: "370 W"}[ports]
    add(slug=f"poe-switch-{ports}-port", cat="switch", badge=f"{ports} Port",
        name=f"{ports} Port PoE Switch",
        tagline=f"Powers and connects up to {ports} cameras or access points over one cable each.",
        chips=[f"{ports} PoE ports", f"{budget} budget", "2 uplinks"],
        desc=f"An unmanaged {ports}-port PoE switch that delivers power and data to IP cameras, access points and IP phones over a single cable, with Gigabit uplinks for the NVR and network. Extended-distance mode supports runs of up to 250 m.",
        specs=[("PoE ports", f"{ports} × 10/100 Mbps PoE"), ("Uplink ports", "2 × Gigabit (1 combo SFP on 16/24 port)" if ports >= 16 else "2 × Gigabit RJ45"),
               ("PoE standard", "IEEE 802.3af / at"), ("PoE budget", budget), ("Extend mode", "Up to 250 m at 10 Mbps"),
               ("Mounting", "Desktop / 19\" rack" if ports >= 16 else "Desktop / wall"), ("Surge protection", "6 kV")],
        features=["Power + data on one cable", "Extended 250 m mode", "Plug-and-play, no configuration", "Surge protection for outdoor cameras"],
        apps=["CCTV installations", "Wi-Fi access points", "IP phones"])

add(slug="ethernet-switch", cat="switch", badge="Gigabit",
    name="Gigabit Ethernet Switch",
    tagline="Fast, reliable wired networking for offices and server racks.",
    chips=["8 to 48 ports", "Gigabit", "Managed options"],
    desc="Gigabit Ethernet switches in 8, 16, 24 and 48 port versions, available as unmanaged or smart-managed models with VLAN and QoS support, ideal for office networks and rack installations.",
    specs=[("Port options", "8 / 16 / 24 / 48 × Gigabit"), ("Uplinks", "SFP uplinks on 24/48 port models"),
           ("Management", "Unmanaged or smart-managed (VLAN, QoS, IGMP)"), ("Switching capacity", "Up to 104 Gbps"),
           ("Mounting", "Desktop / 19\" rack"), ("Power", "Internal power supply")],
    features=["Full Gigabit speed on every port", "VLAN & QoS on managed models", "Rack-mountable", "Low power consumption"],
    apps=["Office networks", "Server racks", "Campus networking"])

# ---------------------------------------------------------------- Dashcam + lock
add(slug="car-dashcam", cat="dashcam", badge="Front + Rear",
    name="Car Dashcam (Front & Rear)",
    tagline="Records every journey in Full HD, front and rear, for safety and insurance claims.",
    chips=["1080p", "Front + rear", "Wi-Fi app"],
    desc="A compact dashcam with Full HD front recording and an optional rear camera, wide-angle lens, night vision and G-sensor that locks footage automatically in case of an impact. Download clips to your phone over Wi-Fi.",
    specs=[("Front camera", "1080p Full HD, 140° wide angle"), ("Rear camera", "720p / 1080p (optional)"),
           ("Night vision", "WDR low-light recording"), ("Storage", "microSD up to 128 GB, loop recording"),
           ("Sensors", "G-sensor emergency lock, parking mode"), ("Connectivity", "Wi-Fi with mobile app")],
    features=["Automatic emergency file lock", "Parking surveillance mode", "Wi-Fi download to phone", "Neat hard-wired installation"],
    apps=["Private cars", "Taxis & cabs", "Commercial fleets"])

add(slug="smart-door-lock", cat="lock", badge="Smart",
    name="Smart Door Lock",
    tagline="Keyless entry by fingerprint, PIN, RFID card or mobile app.",
    chips=["Fingerprint", "PIN & RFID", "App control"],
    desc="A smart digital lock for homes, offices and hotel rooms that opens by fingerprint, PIN code, RFID card, mobile app or mechanical key. Temporary PINs for guests and an access log show who entered and when.",
    specs=[("Unlock methods", "Fingerprint, PIN, RFID card, app, mechanical key"), ("Users", "Up to 100 fingerprints / PINs"),
           ("Power", "4 × AA batteries, low-battery alert, USB emergency power"), ("Security", "Anti-peep PIN, tamper alarm"),
           ("Door types", "Wooden & metal doors, 35 to 90 mm"), ("App features", "Remote access, temporary PINs, access log")],
    features=["Five ways to unlock", "Temporary guest codes", "Access history log", "Professional installation"],
    apps=["Homes & apartments", "Offices & cabins", "Hotels & guest houses"])
