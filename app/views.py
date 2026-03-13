from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView
from django.contrib import messages


from app.form import ContactForm
from app.models import PortFolio


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['portfolios'] = PortFolio.objects.all()
        return context


class ContactView(FormView):
    form_class = ContactForm
    success_url = reverse_lazy("index") + "#contact"

    # Если захотите включить отправку сообщений позже:
    # def form_valid(self, form):
    #     form.save()
    #     messages.success(self.request, "Xabaringiz yuborildi")
    #     return super().form_valid(form)
