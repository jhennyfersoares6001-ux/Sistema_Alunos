from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Aluno, Curso
from .forms import AlunoForm, CursoForm


# ---------- PERMISSÃO: só administradores (is_staff) ----------
def staff_required(view):
    @login_required
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, 'Você não tem permissão para fazer isso. Peça a um administrador.')
            return redirect('pagina_inicial')
        return view(request, *args, **kwargs)
    return wrapper


# ---------- PÁGINA INICIAL (pública) ----------
def pagina_inicial(request):
    return render(request, 'inicio/index.html', {
        'total_alunos': Aluno.objects.count(),
        'total_cursos': Curso.objects.count(),
    })


# ---------- CADASTRO DE USUÁRIO (conta para entrar no sistema) ----------
def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Conta criada! Agora é só entrar.')
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/cadastro.html', {'form': form})


# ---------- ALUNOS ----------
@login_required
def listar_alunos(request):
    busca = request.GET.get('q', '').strip()
    curso_id = request.GET.get('curso', '')

    alunos = Aluno.objects.select_related('curso').all()

    if busca:
        alunos = alunos.filter(Q(nome__icontains=busca) | Q(email__icontains=busca))
    if curso_id.isdigit():
        alunos = alunos.filter(curso_id=int(curso_id))

    return render(request, 'alunos/listar_alunos.html', {
        'alunos': alunos,
        'cursos': Curso.objects.all(),
        'busca': busca,
        'curso_id': curso_id,
    })


@staff_required
def cadastrar_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)

        if form.is_valid():
            aluno = form.save()
            request.session['ultimo_aluno'] = aluno.nome
            messages.success(request, 'Aluno cadastrado com sucesso!')
            return redirect('listar_alunos')
    else:
        form = AlunoForm()

    return render(request, 'alunos/cadastrar_aluno.html', {'form': form})


@staff_required
def editar_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == 'POST':
        form = AlunoForm(request.POST, instance=aluno)

        if form.is_valid():
            aluno = form.save()
            request.session['ultimo_aluno'] = aluno.nome
            messages.success(request, 'Aluno atualizado com sucesso!')
            return redirect('listar_alunos')
    else:
        form = AlunoForm(instance=aluno)

    return render(request, 'alunos/formulario.html', {'form': form})


@staff_required
def excluir_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno excluído com sucesso!')
        return redirect('listar_alunos')

    return render(request, 'alunos/confirmar_exclusao.html', {'aluno': aluno})


# ---------- CURSOS ----------
@login_required
def listar_cursos(request):
    cursos = Curso.objects.all()

    return render(request, 'alunos/listar_cursos.html', {'cursos': cursos})


@staff_required
def cadastrar_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Curso cadastrado com sucesso!')
            return redirect('listar_cursos')
    else:
        form = CursoForm()

    return render(request, 'alunos/formulario_curso.html', {'form': form})


@staff_required
def editar_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)

        if form.is_valid():
            form.save()
            messages.success(request, 'Curso atualizado com sucesso!')
            return redirect('listar_cursos')
    else:
        form = CursoForm(instance=curso)

    return render(request, 'alunos/formulario_curso.html', {'form': form})


@staff_required
def excluir_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso excluído com sucesso!')
        return redirect('listar_cursos')

    return render(request, 'alunos/confirmar_exclusao_curso.html', {'curso': curso})
