student_name=str(input("enter student name:"))
subject_name=str(input("enter subject name:"))
cat1=int(input("enter cat1 mark:"))
cat2=int(input("enter cat2 mark:"))
cat3=int(input("entercat3 mark:"))
CTT=int(input("enter CTT mark:"))
assign_1=int(input("enter assignment mark:"))
assign_2=int(input("enter assignment mark:"))
assign_3=int(input("enter assignment mark:"))
cat_total=cat1+cat2+cat3
cat_average=cat_total/3
assign_total=assign_1+assign_2+assign_3
assign_average=assign_total/3
total_mark_internal=(cat_average*(25/100)+assign_average*(15/100)+CTT*(10/100))
external=int(input("enter external marks:"))
external_marks=external*(50/100)
total_consolidated_mark=total_mark_internal+external_marks
print(student_name,":",  subject_name,":", total_consolidated_mark,":")

    

