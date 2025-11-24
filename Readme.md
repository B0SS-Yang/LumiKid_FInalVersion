# Lumikid Final Plus Ultra Max Pro Version Readme:
## Front-end Setting -- Author: Ziyang Zhang :)

### Very Important:

**Below are all the instructions for running the front end.** You must follow these settings in order for it to work:

1. You must use Expo Go (SDK 52) on an Android phone. **Only this version will work**. Additionally, your phone must be set to Light Mode (not night mode, dark mode, or black mode) in order to run correctly.
2. To run the front-end code, you must first download and install Node.js (https://nodejs.org/en), and ensure that the `npm` command is available in your terminal. If `npm` is not recognized, open ChatGPT and ask: “How do I configure the NPM environment on my computer?” Note that if you are using a Mac (macOS), we cannot guarantee that our front-end app will work without errors. If it fails on macOS, please switch to a Windows machine for testing. We recommend using VS Code; if you find the environment setup difficult, you can use Cursor instead.
3. To use this product normally, make sure that both your front-end (computer) and Expo Go (phone) are connected to the same local network. If they are not, you can try connecting your computer to your phone’s hotspot.

### let's Start: 

Congratulations—if you’ve reached this point, you’ve already set up all required environments. Next, follow the steps below to configure and run the front end:

1. Open Terminal and enter the following command

```bash
npm install
```

2. After all dependencies have been installed, run the following command:

```bash
npm start
```

This will display a QR code for Expo Go. Open Expo Go (**SDK 52 ONLY!!!**) on your Android device and scan the code (**you do not need to log in to Expo Go to use it**). You should then see our login home page (LoginIndexPage). If you see the little sun icon and the **Lumikid** Logo, the app is running correctly. At this point, you can register, verify the email verification code, and then log in. Please make sure to use a real email address; otherwise, you will not receive the verification code needed to activate your account.

#### PS:

1. If you want to test payment functionality, please use the following card number (Stripe test card number):

```
4242 4242 4242 4242
```

> You can enter any expiration date and CVC. (The expiration date must be after today’s date; we suggest using 01/99.) 

2. If you want to test locally, open the `API.ts` file under the `Constants` folder and replace its URL with your machine’s IPv4 address (the same address you set as `Service_URL` in Shen’s `.env` file).

> **Note:** Do not modify the `apis` file in the `utils` folder. That is not the file you should be changing. If you accidentally edit it, press Ctrl+Z to undo your changes.
>
> Please do **not** use `0.0.0.0` or `localhost` as the address, as they will not work.

We hope you encounter no issues when using the front end.

Thank you for using Lumikid. Wishing you good health and a pleasant workday.



## Back-end Setting: -- Author: Linyi Shen

This is a backend service based on **FastAPI** + **Uvicorn**, which provides functions such as voice synthesis, voice recognition, PDF processing, user authentication, email sending, payment subscription, etc. It has been deployed on the Azure cloud service platform for direct call to the front-end.

---

## Online interface address

You can use the backend interface we deploy on Azure directly:

**[https://cs46-3-backend-asf7abasg6b8e6g0.australiaeast-01.azurewebsites.net/](https://cs46-3-backend-asf7abasg6b8e6g0.australiaeast-01.azurewebsites.net/)**

Swagger Document Entrance:
[https://cs46-3-backend-asf7abasg6b8e6g0.australiaeast-01.azurewebsites.net/docs](https://cs46-3-backend-asf7abasg6b8e6g0.australiaeast-01.azurewebsites.net/docs)

---

## Technology Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [OpenAI](https://openai.com/)
- [Edge TTS](https://pypi.org/project/edge-tts/)
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [Supabase](https://supabase.com/)
- [Resend](https://resend.com/)
- [Stripe](https://stripe.com/)
- [PyPDF2](https://pypi.org/project/pypdf2/)

---

## Quick start (highly recommended to use `uv` management)

> This project is built on [uv](https://github.com/charliermarsh/uv). `uv` is a modern Python package management tool with extremely fast speed and automatic creation of virtual environments. It is recommended to use it!

### 1. Install `uv` (if not installed)(MAC/Linux)

```bash
curl -Ls https://astral.sh/uv/install.sh | sh 
```

### 1. Install `uv` (if not installed)(Windows)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Clone Project(You don't have access to this, but we just show it here. Pls just use the file we gave you.)

```bash
git clone https://github.com/linyishen/cs46-backend.git
cd Lumikid-Backend
```

### 3. Installation dependencies

```bash
uv sync
```

> `uv` will automatically create an isolated virtual environment without additional configuration.

---

## Environment variable configuration(optional, we gave you the correct one)

Copy `.env.example` and fill in the necessary API Key:

```bash
cp .env.example .env
```

---

## Start the development server

Start using `uv` (recommended):

```bash
uv run main.py
```

You can also use `uvicorn`:

```bash
uvicorn main:app --reload
```

Local document address:

http://127.0.0.1:8000/docs

---

## Deployment Suggestions

- Recommended platform: Azure (currently deployed)
- Recommended startup method: `uv run main.py` or `uvicorn + gunicorn`



