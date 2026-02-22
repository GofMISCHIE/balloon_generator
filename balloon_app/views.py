import requests
import base64
from django.shortcuts import render
from django.conf import settings

def generator_view(request):
    image_url = None
    error = None
    user_idea = None

    if request.method == "POST":
        user_idea = request.POST.get("idea")

        prompt = f"""
        A professional high-quality photo of a balloon backdrop decoration setup for an event.
        {user_idea}.
        Features elegant balloon arrangements, organic balloon garlands, 
        lush and full balloon clusters, beautiful color combinations.
        The backdrop is set up indoors at an event venue with nice lighting.
        Style: romantic, classy, and elegant event decoration.
        Ultra realistic photography, sharp details, professional event photography,
        8k resolution, beautifully lit.
        """

        API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
        headers = {"Authorization": f"Bearer {settings.HF_API_KEY}"}

        try:
            response = requests.post(API_URL, headers=headers, json={"inputs": prompt}, timeout=60)

            if response.status_code == 200:
                image_base64 = base64.b64encode(response.content).decode("utf-8")
                image_url = f"data:image/png;base64,{image_base64}"
            else:
                error = f"Error: {response.status_code} - {response.text}"

        except Exception as e:
            error = f"Something went wrong: {str(e)}"

    return render(request, "generator.html", {"image_url": image_url, "error": error, "user_idea": user_idea})