
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm


def register_view(request):

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your account was created successfully."
            )

            return redirect("home")

    else:
        form = UserCreationForm()

    return render(
        request,
        "account/register.html",
        {"form": form}
    )
