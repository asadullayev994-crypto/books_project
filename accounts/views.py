# accounts/views.py
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import CustomUserCreationForm

def signup_view(request):
   
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
         
            user = form.save()
            
           
            user_email = form.cleaned_data.get('email')
            username = form.cleaned_data.get('username')

           
            if user_email:
                subject = "Books Project - Ro'yxatdan muvaffaqiyatli o'tdingiz! 📚"
                
              
                message = f"Salom {username},\n\nBooks Project veb-saytida muvaffaqiyatli ro'yxatdan o'tganingiz bilan tabriklaymiz!\nSiz endi istalgan kitoblarni qidirishingiz va mutolaa qilishingiz mumkin.\n\nTashrifingiz uchun rahmat!"
                
               
                html_message = f"""
                <div style="font-family: Arial, sans-serif; padding: 20px; background-color: #f4f4f4; border-radius: 10px;">
                    <h2 style="color: #2c3e50;">Salom, {username}! 👋</h2>
                    <p style="font-size: 16px; color: #34495e;">
                        <b>Books Project</b> veb-saytimizda muvaffaqiyatli ro'yxatdan o'tganingiz bilan sizni chin dildan tabriklaymiz! 🎉
                    </p>
                    <p style="font-size: 14px; color: #7f8c8d;">
                        Bizning platformamiz yordamida siz eng sara kitoblar dunyosiga sho'ng'ishingiz mumkin.
                    </p>
                    <hr style="border: 0; border-top: 1px solid #ccc; margin: 20px 0;">
                    <p style="font-size: 12px; color: #95a5a6; text-align: center;">
                        Bu avtomatik xabar, iltimos javob qaytarmang.
                    </p>
                </div>
                """
                
                from_email = settings.DEFAULT_FROM_EMAIL
                recipient_list = [user_email]

                try:
                
                    send_mail(
                        subject=subject,
                        message=message,
                        from_email=from_email,
                        recipient_list=recipient_list,
                        html_message=html_message,
                        fail_silently=False, 
                    )
                   
                    messages.success(request, "Ro'yxatdan o'tdingiz! Tasdiqlash xati emailingizga yuborildi.")
                except Exception as e:
                   
                    messages.warning(request, f"Ro'yxatdan o'tdingiz, lekin xat yuborishda xatolik bo'ldi: {e}")

           
            return redirect('login') 
        else:
           
            messages.error(request, "Iltimos, shaklni to'g'ri to'ldiring.")
    else:
        
        form = CustomUserCreationForm()
        
    return render(request, 'accounts/signup.html', {'form': form})