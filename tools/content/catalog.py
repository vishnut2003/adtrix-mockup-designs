"""Single list of every service, industry and product category.

Menus, footer links, sidebars, related-item blocks and page URLs are all
built from these lists, so a name or slug only ever changes here.
"""

ELV = [
    dict(slug="cctv-surveillance", name="CCTV Surveillance System", nav="CCTV Surveillance System", short="HD video & remote monitoring", icon="i-cctv"),
    dict(slug="biometric-access-control", name="Biometric Attendance & Access Control", nav="Biometric & Access Control", short="Fingerprint, face & card entry", icon="i-finger"),
    dict(slug="fire-detection-alarm", name="Fire Detection & Alarm System", nav="Fire Detection & Alarm", short="Early warning & instant alerts", icon="i-flame"),
    dict(slug="data-networking", name="Data Networking System", nav="Data Networking System", short="Structured cabling & Wi-Fi", icon="i-network"),
    dict(slug="epabx-intercom", name="EPABX & Intercom System", nav="EPABX & Intercom System", short="Clear internal calling", icon="i-epabx"),
    dict(slug="metal-detectors", name="Metal Detector System", nav="Metal Detector System", short="Walk-through & handheld screening", icon="i-scan"),
    dict(slug="gate-automation", name="Gate Automation System", nav="Gate Automation System", short="Boom barriers & sliding gates", icon="i-gate"),
    dict(slug="it-infrastructure-servers", name="IT Infrastructure & Server Management", nav="IT Infrastructure & Servers", short="Racks, servers & upkeep", icon="i-server"),
    dict(slug="public-address", name="Public Address System", nav="Public Address System", short="Announcements & paging", icon="i-speaker"),
    dict(slug="video-door-phone", name="Video Door Phone System", nav="Video Door Phone System", short="See & talk before you open", icon="i-doorphone"),
    dict(slug="interactive-display-panels", name="Interactive Display Panels", nav="Interactive Display Panels", short="Smart classrooms & boardrooms", icon="i-display"),
]

IT = [
    dict(slug="erp-development", name="ERP Development", nav="ERP Development", short="Automate workflows on one platform", icon="i-erp"),
    dict(slug="web-design-development", name="Web Design & Development", nav="Web Design & Development", short="Fast, responsive business websites", icon="i-web"),
    dict(slug="mobile-app-development", name="Mobile App Development", nav="Mobile App Development", short="Custom Android & iOS apps", icon="i-mobile"),
    dict(slug="security-software-integration", name="Security Software Integration", nav="Security Software Integration", short="CCTV, access & alarms in one view", icon="i-layers"),
    dict(slug="digital-marketing", name="Digital Marketing", nav="Digital Marketing", short="SEO, social media & PPC", icon="i-chart"),
]

SOLUTIONS = [
    dict(slug="banking", name="Banking", nav="Banking", short="Branch, ATM & vault security", icon="i-bank", img="ind-banking.jpg"),
    dict(slug="campus", name="Campus & Education", nav="Campus & Education", short="Safe, smart campuses", icon="i-campus", img="ind-campus.jpg"),
    dict(slug="healthcare", name="Healthcare", nav="Healthcare", short="Patient & staff safety", icon="i-health", img="ind-healthcare.jpg"),
    dict(slug="industrial", name="Industrial", nav="Industrial", short="Plant-wide protection", icon="i-factory", img="ind-industrial.jpg"),
    dict(slug="oil-gas", name="Oil & Gas", nav="Oil & Gas", short="Hazardous-site monitoring", icon="i-drop", img="ind-oil-gas.jpg"),
    dict(slug="real-estate", name="Real Estate", nav="Real Estate", short="Gated society systems", icon="i-building", img="ind-real-estate.jpg"),
    dict(slug="retail", name="Retail", nav="Retail", short="Loss prevention & footfall", icon="i-bag", img="ind-retail.jpg"),
    dict(slug="smart-traffic", name="Smart Traffic", nav="Smart Traffic", short="ANPR & signal monitoring", icon="i-traffic", img="ind-smart-traffic.jpg"),
    dict(slug="transport", name="Transport", nav="Transport", short="Fleet & terminal security", icon="i-bus", img="ind-transport.jpg"),
]

PRODUCT_CATS = [
    dict(slug="cctv", name="CCTV Cameras", nav="CCTV Cameras", short="2 MP to 8 MP network cameras", icon="i-cctv"),
    dict(slug="nvr", name="Network Video Recorders", nav="Network Video Recorders", short="4 to 128 channel NVRs", icon="i-nvr"),
    dict(slug="switch", name="PoE & Ethernet Switches", nav="PoE & Ethernet Switches", short="4 to 24 port switches", icon="i-switch"),
    dict(slug="dashcam", name="Car Dashcams", nav="Car Dashcams", short="Front & rear HD recording", icon="i-car"),
    dict(slug="lock", name="Smart Door Locks", nav="Smart Door Locks", short="Fingerprint, PIN & app access", icon="i-lock"),
]


def by_slug(items):
    return {i["slug"]: i for i in items}
