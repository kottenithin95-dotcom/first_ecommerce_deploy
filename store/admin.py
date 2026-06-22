from django.contrib import admin

from store.models import college_student_details

class details_admin(admin.ModelAdmin):
    list_display=['stu_id','stu_name','stu_branch','stu_gender','stu_mobile1','stu_year','stu_image','stu_resume1']

admin.site.register(college_student_details,details_admin)
