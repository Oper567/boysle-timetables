from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import TimetableEntry, Department, Venue
from .forms import TimetableEntryForm

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

def timetable_list(request):
    entries = TimetableEntry.objects.select_related('department', 'venue').all()

    department_id = request.GET.get('department', '').strip()
    level = request.GET.get('level', '').strip()
    day = request.GET.get('day', '').strip()
    search = request.GET.get('q', '').strip()

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)
    if day:
        entries = entries.filter(day=day)
    if search:
        entries = entries.filter(
            Q(course_code__icontains=search) |
            Q(course_title__icontains=search) |
            Q(venue__name__icontains=search)
        )

    ordered_entries = sorted(
        entries,
        key=lambda e: (WEEKDAYS.index(e.day) if e.day in WEEKDAYS else 99, e.start_time)
    )

    timetable_by_day = {d: [] for d in WEEKDAYS}
    for entry in ordered_entries:
        if entry.day in timetable_by_day:
            timetable_by_day[entry.day].append(entry)

    departments = Department.objects.all()
    levels = TimetableEntry.LEVEL_CHOICES

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': departments,
        'levels': levels,
        'selected_department': department_id,
        'selected_level': level,
        'selected_day': day,
        'search_query': search,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level or day or search),
    })

@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Scheduled {entry.course_code} ({entry.day} at {entry.venue.name}) successfully!")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Add Timetable Entry',
        'button_text': 'Add Entry',
    })

@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code} successfully!")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Edit Entry: {entry.course_code}',
        'button_text': 'Save Changes',
        'entry': entry,
    })

@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Timetable entry for {code} was deleted.")
        return redirect('timetable:list')
    return render(request, 'timetable/timetable_confirm_delete.html', {'entry': entry})

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('timetable:list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Admin privileges activated.")
            return redirect('timetable:list')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})

def admin_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('timetable:list')
