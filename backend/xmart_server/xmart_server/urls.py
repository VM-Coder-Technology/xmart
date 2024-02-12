"""xmart_server URL Configuration."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from xmart_server.settings.common.swagger import schema_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("base/", include("project_utils.urls")),
    path("auth/", include("user.urls")),
    path("seller/", include("seller.urls")),
    path("customer/", include("customer.urls")),
    # path("swagger_json/", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# from django.core.mail import send_mail

# subject = 'Verify your account'
# message = 'Click the link to verify your account'
# from_email ="khuledamini99@gmail.com"
# to_email = ["gamako5691@gosarlar.com"]
# send_mail(subject, message, from_email, to_email)
