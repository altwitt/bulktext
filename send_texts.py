from twilio.rest import Client
import os

# === RECOMMENDED: load credentials from environment ===
# Run once in your shell (Linux/Mac):
#   export TWILIO_ACCOUNT_SID="ACxxxxxxxx..."
#   export TWILIO_AUTH_TOKEN="xxxxxxxx"
# Or on Windows PowerShell:
#   setx TWILIO_ACCOUNT_SID "ACxxxxxxxx..."
#   setx TWILIO_AUTH_TOKEN "xxxxxxxx"

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = "+18777804236"
FLYER_URL = "https://example.com/your-flyer.jpg"

BASE_MESSAGE = '''I'm reaching out to all the parents out there whom I believe could be interested in their own song. Just lemme know when you are.'''


contacts = [
    # === Existing names with added personal messages ===
    {
        "name": "Louisa Koeppel",
        "phone": "+19015550456",
        "personal_message": "Louisa, cousin—you’ve always been supportive, thanks for being you."
    },
    {
        "name": "Allison Howell",
        "phone": "+13129618020",
        "personal_message": "Allison, it’s always good catching up with you."
    },
    {
        "name": "Araxee Ross",
        "phone": "+19012192793",
        "personal_message": "Araxee, sending this along your way—hope you’re well!"
    },
    {
        "name": "Ashley Roach",
        "phone": "+19013567900",
        "personal_message": "Ashley, I thought this might interest you."
    },
    {
        "name": "Ben",
        "phone": "+12022909713",
        "personal_message": "Ben, good to stay connected with you."
    },
    {
        "name": "Christopher Koeppel",
        "phone": "+13179659841",
        "personal_message": "Chris, cousin—couldn’t leave you out of this one!"
    },
    {
        "name": "Emily Selph",
        "phone": "+13129618020",
        "personal_message": "Emily, always glad to share updates with you."
    },
    {
        "name": "Dr. Alan Blanton",
        "phone": "+19018538116",
        "personal_message": "Dr. Blanton, thank you for always being a great support."
    },
    {
        "name": "Dr. ZarZar",
        "phone": "+19014586291",
        "personal_message": "Dr. ZarZar, hope all’s going well with your practice."
    },
    {
        "name": "Dr. Mitchell",
        "phone": "+19017561151",
        "personal_message": "Dr. Mitchell, just wanted to keep you in the loop."
    },
    {
        "name": "Erica Smith",
        "phone": "+19013557477",
        "personal_message": "Erica, cousin—it’s great to share this with you too."
    },
    {
        "name": "Erin",
        "phone": "+19012895901",
        "personal_message": "Erin, hope things are going well with you."
    },
    {
        "name": "Freddie",
        "phone": "+19012148503",
        "personal_message": "Freddie, always good to hear from you."
    },
    {
        "name": "Jemmy Lou",
        "phone": "+19012161302",
        "personal_message": "Jemmy Lou, sending you this with a smile."
    },
    {
        "name": "Joe McClusky",
        "phone": "+19013389879",
        "personal_message": "Joe, always fun keeping up with you."
    },
    {
        "name": "Joe Mooney",
        "phone": "+19017066133",
        "personal_message": "Joe, passing this along your way too."
    },
    {
        "name": "Joe Primicias",
        "phone": "+12707055593",
        "personal_message": "Joe, wishing you all the best these days."
    },
    {
        "name": "Aunt Elisabeth",
        "phone": "+19018490359",
        "personal_message": "Elisabeth, always lovely staying in touch."
    },

    # === Additional names from CSV ===
    {
        "name": "Joey Brown",
        "phone": "+19018265954",
        "personal_message": "Always fun catching up with you, Joey. Hope everything is going well!"
    },
    {
        "name": "John Hasselle",
        "phone": "+19012890914",
        "personal_message": "John, it’s been a while—just wanted to include you on this."
    },
    {
        "name": "Kathy Romine",
        "phone": "+19014849464",
        "personal_message": "Thanks for always being such a great neighbor, Kathy."
    },
    {
        "name": "Katie Southhaven",
        "phone": "+19012387054",
        "personal_message": "Katie, hope Southaven is treating you well!"
    },
    {
        "name": "Kelseyyy",
        "phone": "+18033673998",
        "personal_message": "Kelsey, it’s always great chatting with you."
    },
    {
        "name": "Loai",
        "phone": "+17736537522",
        "personal_message": "Loai, sending this your way—hope you’re doing great."
    },
    {
        "name": "Lori Jenkins",
        "phone": "+17313002570",
        "personal_message": "Lori, wishing you all the best lately!"
    },
    {
        "name": "Marcus",
        "phone": "+19014647678",
        "personal_message": "Marcus, just thought you’d like to see this too."
    },
    {
        "name": "Mark Wldowski",
        "phone": "+14079609318",
        "personal_message": "Mark, hope Florida is treating you well!"
    },
    {
        "name": "Marta Herrmann",
        "phone": "+19016055090",
        "personal_message": "Marta, cousin—it’s always a joy keeping you in the loop!"
    },
    {
        "name": "Mary Catherine McHenry",
        "phone": "+12036502229",
        "personal_message": "Mary Catherine, sending you this with warm regards."
    },
    {
        "name": "Mat Dvorachek",
        "phone": "+12628941542",
        "personal_message": "Mat, hope all’s going well at NV5!"
    },
    {
        "name": "Melissa From Grow Therapy",
        "phone": "+14237427157",
        "personal_message": "Melissa, hope therapy practice is thriving."
    },
    {
        "name": "Melissa Hasselle",
        "phone": "+19013362277",
        "personal_message": "Melissa, wanted to pass this along to you too."
    },
    {
        "name": "Mike Barz",
        "phone": "+19014838397",
        "personal_message": "Mike, always a pleasure connecting with you."
    },
    {
        "name": "Nick Citrone",
        "phone": "+19013179383",
        "personal_message": "Nick, thanks for being a solid friend."
    },
    {
        "name": "Patrick Jeffries",
        "phone": "+19012294782",
        "personal_message": "Patrick, hope you’re doing well these days."
    },
    {
        "name": "Sharon Hudson",
        "phone": "+19014099626",
        "personal_message": "Sharon, wanted to make sure you had this too."
    },
    {
        "name": "Steve Mimms",
        "phone": "+19014612732",
        "personal_message": "Steve, good to stay in touch with you."
    },
    {
        "name": "Susan Garrett-Mommenstein",
        "phone": "+19016023186",
        "personal_message": "Susan, sending warm regards to you and the family."
    },
    {
        "name": "Victoria Machi",
        "phone": "+19018280897",
        "personal_message": "Victoria, hope life is treating you well!"
    },
    {
        "name": "Virginia Smith",
        "phone": "+19014280410",
        "personal_message": "Virginia, always happy to share updates with you."
    },
    # Placeholder entry for cousin Adam Benton (not in CSV snippet)
    
]

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# for name, phone in contacts.items():
#     do_phone(name, phone)

def do_phone(name, number):
    first_name = name.split()[0]
    body = f"Hey there {first_name}. {BASE_MESSAGE}"

    try:
        msg = client.messages.create(
            body=body,
            from_=FROM_NUMBER,
            to=number,
            media_url=[FLYER_URL]
        )
        print(f"Sent to {name} ({number}): SID {msg.sid}")
    except Exception as e:
        print(f"Failed to send to {name} ({number}): {e}")

do_phone("Test", "+19014851230")  # Test with your own number first!

