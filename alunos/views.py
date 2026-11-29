from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404

from .models import Aluno, Curso
from .forms import AlunoForm, CursoForm


# PÁGINA INICIAL 
def pagina_inicial(request):
    return render(request, 'inicio/index.html', {
        'total_alunos': Aluno.objects.count(),
        'total_cursos': Curso.objects.count(),
    })


# CADASTRO DE USUÁRIO 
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


# ALUNOS
@login_required
def listar_alunos(request):
    alunos = Aluno.objects.all()
    cursos = Curso.objects.all()

    return render(request, 'alunos/listar_alunos.html', {
        'alunos': alunos,
        'cursos': cursos
    })


@login_required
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

    return render(request, 'alunos/cadastrar_aluno.html', {
        'form': form
    })


@login_required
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


@login_required
def excluir_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno excluído com sucesso!')
        return redirect('listar_alunos')

    return render(request, 'alunos/confirmar_exclusao.html', {'aluno': aluno})


# CURSOS 
@login_required
def listar_cursos(request):
    cursos = Curso.objects.all()

    return render(request, 'alunos/listar_cursos.html', {'cursos': cursos})


@login_required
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


@login_required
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


@login_required
def excluir_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso excluído com sucesso!')
        return redirect('listar_cursos')

    return render(request, 'alunos/confirmar_exclusao_curso.html', {'curso': curso})
