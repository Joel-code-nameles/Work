from django.shortcuts import render , redirect
from django.contrib import messages
from . import models

# Create your views here.
def Project_Submission(request):
    try:
        if request.method == 'POST':
            username = request.POST.get('username')
            email = request.POST.get('email')
            course = request.POST.get('course')
            assignment = request.POST.get('assignment')
            file = request.POST.get('file')
            note = request.POST.get('note')

            if not username or not email or not course or not assignment or not file or not note:
                messages.error(request, 'All Field required')
                return redirect('submission')

            user = models.Register.objects.create(
                username=username,
                email=email,
                course = course,
                assignment = assignment,
                file = file,
                note = note
                )
            user.save()
            messages.success(request, 'Assignment successfully sent')
            return redirect('submission')

        return render(request, 'submission.html')

    except Exception as e:
        print(f"Unexpected Error: {e}")
