
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User

from .forms import TicketForm
from .models import Ticket


def home(request):
    return render(request, 'tickets/home.html')



def login_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if user.is_superuser:
                return redirect('admin_dashboard')
            elif user.is_staff:
                return redirect('staff_dashboard')
            else:
                return redirect('my_tickets')

        else:
            error = 'Invalid username or password.'

    return render(
        request,
        'tickets/login.html',
        {'error': error}
    )

def register_view(request):

    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            error = 'Passwords do not match.'

        elif User.objects.filter(username=username).exists():
            error = 'Username already exists.'

        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            return redirect('login')

    return render(
        request,
        'tickets/register.html',
        {'error': error}
    )

@login_required
def create_ticket(request):

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()

            return redirect('my_tickets')

    else:
        form = TicketForm()

    return render(
        request,
        'tickets/create_ticket.html',
        {'form': form}
    )


@login_required
def my_tickets(request):

    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tickets/my_tickets.html',
        {'tickets': tickets}
    )


@login_required
def ticket_detail(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        created_by=request.user
    )

    return render(
        request,
        'tickets/ticket_detail.html',
        {'ticket': ticket}
    )
@user_passes_test(lambda user: user.is_superuser, login_url='login')
def admin_dashboard(request):

    tickets = Ticket.objects.all().order_by('-created_at')

    total_tickets = tickets.count()
    open_tickets = tickets.filter(status='Open').count()
    in_progress_tickets = tickets.filter(status='In Progress').count()
    resolved_tickets = tickets.filter(status='Resolved').count()

    staff_users = User.objects.filter(is_staff=True)

    return render(
        request,
        'tickets/admin_dashboard.html',
        {
            'tickets': tickets,
            'total_tickets': total_tickets,
            'open_tickets': open_tickets,
            'in_progress_tickets': in_progress_tickets,
            'resolved_tickets': resolved_tickets,
            'staff_users': staff_users,
        }
    )


@user_passes_test(lambda user: user.is_superuser, login_url='login')
def update_ticket(request, ticket_id):

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':

        new_status = request.POST.get('status')

        allowed_statuses = [
            'Open',
            'In Progress',
            'Resolved',
            'Closed'
        ]

        if new_status in allowed_statuses:
            ticket.status = new_status

            assigned_id = request.POST.get('assigned_to')

            if assigned_id:
                staff = get_object_or_404(
                    User,
                    id=assigned_id,
                    is_staff=True,
                    is_superuser=False
                )
                ticket.assigned_to = staff
            else:
                ticket.assigned_to = None

            ticket.save()

    return redirect('admin_dashboard')

@user_passes_test(
    lambda user: user.is_staff and not user.is_superuser,
    login_url='login'
)
def staff_dashboard(request):

    tickets = Ticket.objects.filter(
        assigned_to=request.user
    ).order_by('-created_at')

    total_assigned = tickets.count()
    open_count = tickets.filter(status='Open').count()
    in_progress_count = tickets.filter(status='In Progress').count()
    resolved_count = tickets.filter(status='Resolved').count()

    return render(
        request,
        'tickets/staff_dashboard.html',
        {
            'tickets': tickets,
            'total_assigned': total_assigned,
            'open_count': open_count,
            'in_progress_count': in_progress_count,
            'resolved_count': resolved_count,
        }
    )
@user_passes_test(
    lambda user: user.is_staff and not user.is_superuser,
    login_url='login'
)
def staff_update_ticket(request, ticket_id):

    if request.method != 'POST':
        return redirect('staff_dashboard')

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        assigned_to=request.user
    )

    new_status = request.POST.get('status')

    allowed_statuses = [
        'Open',
        'In Progress',
        'Resolved',
        'Closed'
    ]

    if new_status in allowed_statuses:
        ticket.status = new_status
        ticket.save()

    return redirect('staff_dashboard')

def logout_view(request):
    logout(request)
    return redirect('login')