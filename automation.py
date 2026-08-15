import os, json, requests
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()
LINKEDIN_TOKEN = os.getenv("LINKEDIN_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_KEY")
PERSON_ID = os.getenv("PERSON_ID")

# Configs

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-2.5-flash:generateContent"
    f"?key={GEMINI_KEY}"
)

LINKEDIN_URL = "https://api.linkedin.com/rest/posts"


# =========================
# STEP 1: Generate LinkedIn Post
# =========================

def generate_post():
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": (
                            "Generate a LinkedIn post about a trending topic "
                            "in tech, AI, or career growth. "
                            "Return ONLY valid JSON in this format:\n"
                            '{"topic":"...","post_text":"..."}'
                        )
                    }
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.8,
            "responseMimeType": "application/json"
        }
    }

    response = requests.post(
        GEMINI_URL,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    raw_json = data["candidates"][0]["content"]["parts"][0]["text"]

    return json.loads(raw_json)


# =========================
# STEP 2: Post to LinkedIn
# =========================

def post_to_linkedin(post_text):
    headers = {
        "Authorization": f"Bearer {LINKEDIN_TOKEN}",
        "LinkedIn-Version": "202604",
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json",
    }

    body = {
        "author": f"urn:li:person:{PERSON_ID}",
        "commentary": post_text,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": []
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False
    }

    response = requests.post(
        LINKEDIN_URL,
        headers=headers,
        json=body,
        timeout=60
    )

    response.raise_for_status()

    return response.status_code


# =========================
# STEP 3: Log Results
# =========================

def log(topic, status):
    with open("post_log.txt", "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now()} | Status: {status} | Topic: {topic}\n"
        )


# =========================
# MAIN
# =========================

def main():
    try:
        print("Generating content...")

        content = generate_post()

        print(f"Topic: {content['topic']}")

        print("Posting to LinkedIn...")

        status = post_to_linkedin(content["post_text"])

        print(f"Done! Status Code: {status}")

        log(content["topic"], status)

    except requests.exceptions.RequestException as e:
        print("Network/API Error:")
        print(e)

    except json.JSONDecodeError:
        print("Gemini did not return valid JSON.")

    except KeyError as e:
        print(f"Missing key in response: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")


if __name__ == "__main__":
    main()