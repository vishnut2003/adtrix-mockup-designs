"""Copy for the 11 ELV service pages. Original text written for Adtrix."""

PAGES = []

PAGES.append(dict(
    slug="cctv-surveillance",
    meta="CCTV camera installation in Lucknow by Adtrix Technology: HD and IP cameras, NVRs, remote mobile viewing, night vision and AMC for homes, offices and industry.",
    h1='CCTV <span class="hl">Surveillance System</span>',
    intro="HD and IP camera systems that let you see every corner of your property, live or recorded, from your phone, wherever you are.",
    banner="svc-cctv-wall.jpg", img="svc-cctv-pole.jpg", img_alt="Outdoor IP CCTV cameras installed on a pole",
    overview=dict(
        heading="Clear Video, Day and Night, From Anywhere",
        lead="A well-planned CCTV system deters theft, settles disputes and gives you peace of mind. We design it around your property, not a one-size package.",
        body=["Our engineers survey your site to decide the right camera types, positions and lenses, then plan storage so you keep the footage you need for as long as you need it.",
              "Every system is set up for mobile viewing, so you can check your home, shop or factory from your phone, and receive alerts when something unusual happens."],
        benefits=["2 MP to 8 MP IP cameras", "Colour night vision options", "Live view on mobile & PC", "Smart motion & intrusion alerts"],
    ),
    features_heading="Everything a Modern Surveillance System Needs",
    features=[("i-eye", "HD & 4K Clarity", "Read number plates and recognise faces with 2 MP to 8 MP network cameras."),
              ("i-bolt", "Night Vision", "IR and full-colour night cameras that keep recording clearly after dark."),
              ("i-mobile", "Remote Viewing", "Watch live and recorded video from anywhere on your phone or laptop."),
              ("i-alert", "Intelligent Alerts", "Line-crossing, intrusion and motion alerts that cut out false alarms."),
              ("i-server", "Reliable Recording", "NVRs sized for 7 to 90 days of footage, with backup options."),
              ("i-network", "PoE Installation", "Power and data over one cable for a neat, dependable setup.")],
    uses=dict(home="Watch the gate, parking and entrances from your phone, and check on family or staff while you are away.",
              office="Cover entries, cash counters, stock rooms and workstations, with footage you can review in minutes.",
              industrial="Perimeter, loading bays and production lines on one system, with long-range and weatherproof cameras."),
    products=["cctv", "nvr", "switch"],
    industries=["retail", "industrial", "real-estate", "banking"],
    faqs=[("How many cameras do I need?", "It depends on your layout and what you want to see. During the free site survey we mark each camera position and explain what it will cover before you approve the plan."),
          ("Can I watch the cameras on my phone?", "Yes. Every system we install is configured for live and recorded viewing on Android and iOS, and on your laptop."),
          ("How many days of recording will I get?", "Typically 15 to 30 days, depending on the number of cameras, resolution and hard-disk size. We size the storage to your requirement."),
          ("Do the cameras work during a power cut?", "With a UPS or inverter backup for the NVR and PoE switch, recording continues during power cuts. We recommend the right backup during the survey."),
          ("Do you offer maintenance after installation?", "Yes. We offer AMC plans with periodic health checks, cleaning and priority service visits.")],
    related=[("elv", "biometric-access-control"), ("elv", "video-door-phone"), ("it", "security-software-integration")],
))


from content.elv_more import PAGES as _MORE  # noqa: E402
PAGES.extend(_MORE)
