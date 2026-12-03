from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import TimetableEntry, Department
from .forms import TimetableEntryForm

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']


def timetable_list(request):
    entries = TimetableEntry.objects.select_related('department', 'venue').all()

    department_id = request.GET.get('department', '').strip()
    level = request.GET.get('level', '').strip()
    selected_day = request.GET.get('day', '').strip()

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)

    ordered_entries = sorted(
        entries,
        key=lambda e: (WEEKDAYS.index(e.day) if e.day in WEEKDAYS else 99, e.start_time)
    )

    timetable_by_day = {d: [] for d in WEEKDAYS}
    for entry in ordered_entries:
        if entry.day in timetable_by_day:
            timetable_by_day[entry.day].append(entry)

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': Department.objects.all(),
        'levels': TimetableEntry.LEVEL_CHOICES,
        'selected_department': department_id,
        'selected_level': level,
        'selected_day': selected_day,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level or selected_day),
    })


@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Added {entry.course_code} on {entry.day} at {entry.venue.name}.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Add Timetable Entry',
        'button_text': 'Save Entry',
    })


@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code}.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Edit {entry.course_code}',
        'button_text': 'Update Entry',
        'entry': entry,
    })


@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Deleted {code}.")
        return redirect('timetable:list')
    return render(request, 'timetable/timetable_confirm_delete.html', {'entry': entry})


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('timetable:list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Signed in as administrator.")
            return redirect('timetable:list')
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})


def admin_logout(request):
    logout(request)
    messages.info(request, "Logged out.")
    return redirect('timetable:list')
