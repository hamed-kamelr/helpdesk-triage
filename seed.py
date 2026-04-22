"""
Run once to populate the database with 10 realistic demo tickets.
No API calls — AI fields are pre-filled with realistic sample data.

Usage:
    python seed.py
"""

import asyncio
from datetime import datetime, timedelta, timezone
from backend.database import engine, Base, SessionLocal
from backend.models import Ticket

SEED_TICKETS = [
    {
        "title": "All staff locked out of corporate network — complete VPN failure",
        "description": "Since 08:15 this morning, no one in the Manchester office (approx. 80 staff) can connect to the corporate VPN. Error: 'Authentication server unreachable'. The issue started immediately after last night's scheduled maintenance window. Remote workers are completely unable to access internal systems, shared drives, or email. Business operations are at a standstill.",
        "submitter_name": "Claire Hutchinson",
        "submitter_email": "c.hutchinson@acmecorp.com",
        "status": "in_progress",
        "category": "network",
        "urgency": "critical",
        "assigned_queue": "escalation_team",
        "ai_reasoning": "Full site VPN outage blocking 80 users from all internal systems. Explicit business halt after maintenance window suggests misconfiguration. Critical urgency.",
        "suggested_response": "Hi Claire, thank you for the detailed report. A full VPN outage affecting your entire Manchester office is our highest priority right now.\n\nOur network team has been alerted and we believe last night's maintenance may have caused an authentication server misconfiguration. We are working to restore access immediately and estimate resolution within 30-60 minutes.\n\nAs a temporary workaround, users who need urgent access to email can use Outlook Web Access at mail.acmecorp.com. We will post updates here every 15 minutes until fully resolved.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=2),
    },
    {
        "title": "Laptop won't boot after Windows 11 forced update",
        "description": "My Dell XPS 15 (asset tag: DL-4421) is stuck in a boot loop after Windows 11 24H2 installed automatically overnight. It shows the Windows logo then reboots. I've tried holding F8 for recovery mode but it goes straight past it. I have a client presentation in 2 hours and all my files are on this machine.",
        "submitter_name": "James Okafor",
        "submitter_email": "j.okafor@acmecorp.com",
        "status": "open",
        "category": "hardware",
        "urgency": "high",
        "assigned_queue": "tech_priority",
        "ai_reasoning": "Boot loop caused by forced OS update with specific asset tag. High urgency due to imminent client meeting and inaccessible files.",
        "suggested_response": "Hi James, I can see this is time-sensitive with your presentation coming up. Let's tackle this from two angles simultaneously.\n\nFor immediate relief: log into OneDrive via any browser (onedrive.com) — your recent documents should be synced there. If you have access to a spare laptop, IT can set you up quickly.\n\nFor the boot issue: please try powering off completely, then hold Shift while pressing the power button to force WinRE. If that works, select 'Troubleshoot → Uninstall Updates → Quality Update'. A technician can also come to your desk within the next 20 minutes — shall I dispatch one now?",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=1),
    },
    {
        "title": "Shared network drive G: inaccessible for Finance team",
        "description": "Since Monday morning, the entire Finance department (12 users) cannot access the G: drive (\\\\fileserver01\\Finance). We get 'Windows cannot access \\\\fileserver01\\Finance' error code 0x80070035. The drive mapping is still shown in Windows Explorer but just hangs when clicked. Other departments appear unaffected. Month-end reporting is due Friday.",
        "submitter_name": "Priya Sharma",
        "submitter_email": "p.sharma@acmecorp.com",
        "status": "open",
        "category": "network",
        "urgency": "high",
        "assigned_queue": "tech_priority",
        "ai_reasoning": "Shared drive failure blocking 12 Finance users with month-end deadline Friday. Error code and server path provided. High urgency.",
        "suggested_response": "Hi Priya, error 0x80070035 on a mapped drive typically indicates a network path or share permission issue, which fits with only Finance being affected.\n\nOur team is investigating fileserver01 now. In the meantime, please ask your team to try accessing the share directly via Run > \\\\fileserver01\\Finance to bypass the drive mapping. If that also fails, it confirms a server-side permission change.\n\nGiven your Friday deadline, this is our current priority. I'll update you within the hour with a resolution or workaround.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=5),
    },
    {
        "title": "Outlook 365 keeps crashing when opening attachments",
        "description": "Outlook crashes every time I try to open a PDF or Word attachment. The app just closes with no error message. Started happening yesterday after an Office update. I'm running Office 365 version 2403 on Windows 11. Tried repairing Office through Control Panel but it didn't help. Other colleagues on the same version are not affected.",
        "submitter_name": "Marcus Webb",
        "submitter_email": "m.webb@acmecorp.com",
        "status": "open",
        "category": "software",
        "urgency": "medium",
        "assigned_queue": "tech_standard",
        "ai_reasoning": "Outlook crash on attachment open post-update, isolated to one user. Office version provided. Medium urgency — affects productivity but not blocking.",
        "suggested_response": "Hi Marcus, this sounds like a profile corruption or add-in conflict introduced by the Office update, which would explain why colleagues on the same version aren't affected.\n\nPlease try these steps: (1) Open Outlook in safe mode by holding Ctrl while launching it — if attachments open fine, an add-in is the culprit. (2) If safe mode doesn't help, run: outlook.exe /cleanprofile from Run.\n\nIf neither resolves it, I can arrange a remote session to rebuild your Outlook profile, which takes about 10 minutes. Would this afternoon work for you?",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=8),
    },
    {
        "title": "New starter setup request — Dev team, starts Monday",
        "description": "We have a new software developer, Anya Petrova, starting Monday 28th April. She will need: MacBook Pro 14\" (M3), access to GitHub, Jira, and AWS Dev environment, VPN credentials, and a parking permit. Manager: Tom Walsh (t.walsh@acmecorp.com). Please confirm setup timeline.",
        "submitter_name": "Tom Walsh",
        "submitter_email": "t.walsh@acmecorp.com",
        "status": "open",
        "category": "general",
        "urgency": "medium",
        "assigned_queue": "general_support",
        "ai_reasoning": "New employee onboarding request with specific equipment and access requirements. Medium urgency due to Monday start date (3 days away).",
        "suggested_response": "Hi Tom, thanks for the advance notice — three days gives us enough time to get everything in order for Anya.\n\nI've raised provisioning requests for: MacBook Pro 14\" M3 (will be ready Friday), GitHub/Jira/AWS Dev access (configured by end of Thursday), VPN credentials (included with equipment), and a parking permit application (HR will contact Anya directly).\n\nAnya's welcome pack with login details will be left at reception by 09:00 on Monday. I'll send you a confirmation email once all items are checked off.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=10),
    },
    {
        "title": "Active Directory account locked — cannot access any systems",
        "description": "I've been locked out of my AD account and can't log into my computer, email, or any internal tools. It happened right after I changed my password yesterday afternoon. I have a meeting with the CTO in 45 minutes that I need to prepare for. Employee ID: EMP-2847.",
        "submitter_name": "Rachel Simmons",
        "submitter_email": "r.simmons.personal@gmail.com",
        "status": "resolved",
        "category": "access",
        "urgency": "high",
        "assigned_queue": "account_team",
        "ai_reasoning": "Complete AD lockout blocking all system access. Time-critical due to CTO meeting in 45 minutes. Employee ID provided.",
        "suggested_response": "Hi Rachel, complete AD lockouts after a password change are usually caused by cached credentials on a mobile device or secondary machine still using the old password.\n\nI've unlocked your account now (EMP-2847) — please try logging in immediately. While you do that, please check your phone's email app, Teams mobile, and any other connected devices and update the password there to prevent it locking again.\n\nGiven your meeting in 45 minutes, I'm available on extension 2001 if the login fails so we can resolve it immediately by phone.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=3),
    },
    {
        "title": "Office printer on Floor 2 printing garbled text",
        "description": "The HP LaserJet Pro (printer name: HP-FLOOR2-01) is printing random symbols and garbled text instead of documents. Started this morning. Affects everyone on the floor — tried from multiple computers and even printed a test page which also came out corrupted. The printer on Floor 3 is working fine.",
        "submitter_name": "David Chen",
        "submitter_email": "d.chen@acmecorp.com",
        "status": "open",
        "category": "hardware",
        "urgency": "medium",
        "assigned_queue": "tech_standard",
        "ai_reasoning": "Printer producing corrupted output across multiple computers, isolated to one device. Corrupted test page suggests hardware or driver/firmware issue.",
        "suggested_response": "Hi David, garbled output on the test page itself points to either a corrupted printer firmware or a hardware fault — it's not a driver issue since it affects multiple machines.\n\nOur first step is a firmware reset: please turn the printer off, hold the Cancel button, turn it back on, and keep holding until the ready light flashes. This clears the print buffer and resets firmware settings.\n\nIf that doesn't resolve it, we'll need to send a technician to inspect the formatter board. In the meantime, Floor 3's printer (HP-FLOOR3-01) is available. I'll aim to have Floor 2 back online by end of day.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=4),
    },
    {
        "title": "Microsoft Teams — no audio on calls since yesterday",
        "description": "My microphone and speakers stopped working in Teams calls yesterday afternoon. The audio works fine in all other apps (Zoom, Spotify, system sounds). In Teams settings, the correct devices are selected but during a call the audio meter doesn't move when I speak. Running Teams version 24033.1900 on Windows 11.",
        "submitter_name": "Sophie Laurent",
        "submitter_email": "s.laurent@acmecorp.com",
        "status": "in_progress",
        "category": "software",
        "urgency": "medium",
        "assigned_queue": "tech_standard",
        "ai_reasoning": "Teams-specific audio failure with audio working in other apps. Version number provided. Medium urgency — affects communication but has workarounds.",
        "suggested_response": "Hi Sophie, since audio works in other apps, this is almost certainly a Teams-specific permissions or process issue rather than a hardware problem.\n\nPlease try these steps in order: (1) Sign out of Teams completely and sign back in. (2) Go to Windows Settings → Privacy → Microphone and ensure 'Microsoft Teams' has permission. (3) If still failing, clear the Teams cache: close Teams, press Win+R, type %appdata%\\Microsoft\\Teams, and delete the contents of the Cache folder.\n\nStep 3 resolves this in most cases. If not, I'll arrange a remote session — a fresh Teams installation usually fixes it completely.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=18),
    },
    {
        "title": "Request Adobe Creative Cloud licence for Marketing team",
        "description": "Our new graphic designer, Ben Torres, needs an Adobe Creative Cloud All Apps licence. He's been using the free trial for 2 weeks and it expired today. He needs Photoshop, Illustrator, and Premiere Pro for ongoing client projects. Cost centre: MKT-004. Manager approval: attached.",
        "submitter_name": "Nina Okafor",
        "submitter_email": "n.okafor@acmecorp.com",
        "status": "closed",
        "category": "software",
        "urgency": "low",
        "assigned_queue": "general_support",
        "ai_reasoning": "Software licence procurement request with cost centre and manager approval provided. Low urgency — trial expired but work can continue with temporary workarounds.",
        "suggested_response": "Hi Nina, thanks for sending this through with the cost centre and manager approval — that speeds things up considerably.\n\nI've submitted the Adobe Creative Cloud All Apps licence request for Ben Torres against cost centre MKT-004. Adobe licences typically provision within 2-4 hours once approved by our software procurement team, who will process it today.\n\nBen will receive an activation email directly from Adobe. If he needs specific Creative Cloud apps urgently in the meantime, I can grant him temporary access to our shared licence. I'll confirm once his personal licence is active.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(days=2),
    },
    {
        "title": "Dual monitor setup not detected after desk move",
        "description": "I moved desks last Friday and since reconnecting my setup, my second monitor (Dell U2722D) isn't being detected. The display adapter shows in Device Manager without errors. I've swapped cables and tried both DisplayPort and HDMI but the monitor just shows 'No signal'. My laptop is a ThinkPad X1 Carbon Gen 11. The monitor works fine on a colleague's laptop.",
        "submitter_name": "Leo Hartmann",
        "submitter_email": "l.hartmann@acmecorp.com",
        "status": "open",
        "category": "hardware",
        "urgency": "low",
        "assigned_queue": "tech_standard",
        "ai_reasoning": "External monitor not detected after physical desk move. Driver intact, cables swapped, monitor confirmed working on another machine. Likely dock or display adapter issue.",
        "suggested_response": "Hi Leo, since the monitor works on another laptop and your cables are fine, the issue is most likely the dock or your laptop's display output driver.\n\nPlease try: (1) Press Win + Ctrl + Shift + B to restart your graphics driver — this takes 2 seconds and fixes this surprisingly often. (2) If using a dock, connect the monitor directly to your laptop's Thunderbolt/USB-C port to rule out the dock.\n\nIf the direct connection works, your dock likely needs a firmware update or replacement. If it still shows no signal with a direct connection, I'll arrange for a replacement USB-C display adapter to be sent to your desk today.",
        "created_at": datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(days=1),
    },
]


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as session:
        for data in SEED_TICKETS:
            ticket = Ticket(**data)
            session.add(ticket)
        await session.commit()
        print(f"Seeded {len(SEED_TICKETS)} tickets successfully.")


if __name__ == "__main__":
    asyncio.run(seed())
