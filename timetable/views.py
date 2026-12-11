from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import TimetableEntry, Department, Venue
from .forms import TimetableEntryForm, DepartmentForm, VenueForm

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
    if day and day in WEEKDAYS:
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

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': Department.objects.all(),
        'levels': TimetableEntry.LEVEL_CHOICES,
        'selected_department': department_id,
        'selected_level': level,
        'selected_day': day,
        'search_query': search,
        'total_count': len(ordered_entries),
        'dept_count': Department.objects.count(),
        'venue_count': Venue.objects.count(),
        'entry_count': TimetableEntry.objects.count(),
        'has_filters': bool(department_id or level or day or search),
    })


@login_required(login_url='timetable:login')
def manage_resources(request):
    dept_form = DepartmentForm()
    venue_form = VenueForm()

    if request.method == 'POST':
        action = request.POST.get('action', '')
        if action == 'add_dept':
            dept_form = DepartmentForm(request.POST)
            if dept_form.is_valid():
                d = dept_form.save()
                messages.success(request, f"Department '{d.name}' added.")
                return redirect('timetable:manage')
        elif action == 'add_venue':
            venue_form = VenueForm(request.POST)
            if venue_form.is_valid():
                v = venue_form.save()
                messages.success(request, f"Venue '{v.name}' added.")
                return redirect('timetable:manage')
        elif action == 'del_dept':
            d = get_object_or_404(Department, pk=request.POST.get('id'))
            name = d.name
            d.delete()
            messages.success(request, f"Removed department '{name}'.")
            return redirect('timetable:manage')
        elif action == 'del_venue':
            v = get_object_or_404(Venue, pk=request.POST.get('id'))
            name = v.name
            v.delete()
            messages.success(request, f"Removed venue '{name}'.")
            return redirect('timetable:manage')

    return render(request, 'timetable/manage_resources.html', {
        'dept_form': dept_form,
        'venue_form': venue_form,
        'departments': Department.objects.all(),
        'venues': Venue.objects.all(),
    })


@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Scheduled {entry.course_code} on {entry.day} at {entry.venue.name}.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Schedule New Class',
        'button_text': 'Add Timetable Entry',
        'missing_prereqs': (Department.objects.count() == 0 or Venue.objects.count() == 0),
    })


@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code} successfully.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Edit Class: {entry.course_code}',
        'button_text': 'Save Changes',
        'entry': entry,
        'missing_prereqs': False,
    })


@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Deleted timetable entry for {code}.")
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
            next_url = request.GET.get('next') or 'timetable:list'
            return redirect(next_url)
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})


def admin_logout(request):
    logout(request)
    messages.info(request, "You have signed out.")
    return redirect('timetable:list')
