from django.shortcuts import render

def employee_list(request):

    employees = [
        {
            'name': 'Anu',
            'job_title': 'HR Manager',
            'salary': 30000,
            'is_full_time': True
        },
        {
            'name': 'Rahul',
            'job_title': 'Developer',
            'salary': 25000,
            'is_full_time': False
        },
        {
            'name': 'Meera',
            'job_title': 'Accountant',
            'salary': 28000,
            'is_full_time': True
        }
    ]

    return render(request, 'employee_list.html', {
        'employees': employees
    })