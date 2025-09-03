from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from .models import Persona, Tarea
from .serializers import PersonaSerializer, TareaSerializer

# -------------------
# PERSONAS
# -------------------

# Listar y crear personas
class PersonaList(generics.ListCreateAPIView):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

    def get(self, request):
        personas = Persona.objects.all()
        serializer = PersonaSerializer(personas, many=True)
        if not personas:
            raise NotFound('No se encontraron personas.')
        return Response({'success': True, 'detail': 'Listado de personas.', 'data': serializer.data}, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = PersonaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'success': True, 'detail': 'Persona creada correctamente.', 'data': serializer.data}, status=status.HTTP_201_CREATED)


# Actualizar persona
class ActualizarPersona(generics.UpdateAPIView):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

    def put(self, request, pk):
        persona = get_object_or_404(Persona, pk=pk)
        email = request.data.get('email', None)

        # Verificar duplicado de email
        if email and email != persona.email:
            if Persona.objects.filter(email=email).exclude(pk=pk).exists():
                return Response({'email': ['Persona con este email ya existe.']}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PersonaSerializer(persona, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'success': True, 'detail': 'Persona actualizada correctamente.', 'data': serializer.data}, status=status.HTTP_200_OK)


# Eliminar persona
class EliminarPersona(generics.DestroyAPIView):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

    def delete(self, request, pk):
        persona = get_object_or_404(Persona, pk=pk)
        persona.delete()
        return Response({'success': True, 'detail': 'Persona eliminada correctamente.'}, status=status.HTTP_204_NO_CONTENT)


# Buscar persona por documento
class PersonaByDocumento(generics.ListAPIView):
    serializer_class = PersonaSerializer

    def get(self, request, documento):
        persona = Persona.objects.filter(documento=documento).first()
        if not persona:
            raise NotFound('No se encontró una persona con ese documento.')
        serializer = PersonaSerializer(persona)
        return Response({'success': True, 'detail': 'Persona encontrada.', 'data': serializer.data}, status=status.HTTP_200_OK)


# -------------------
# TAREAS
# -------------------

# Listar y crear tareas
class TareaList(generics.ListCreateAPIView):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer

    def get(self, request):
        tareas = Tarea.objects.all()
        serializer = TareaSerializer(tareas, many=True)
        if not tareas:
            raise NotFound('No se encontraron tareas.')
        return Response({'success': True, 'detail': 'Listado de tareas.', 'data': serializer.data}, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TareaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'success': True, 'detail': 'Tarea creada correctamente.', 'data': serializer.data}, status=status.HTTP_201_CREATED)


# Actualizar tarea
class ActualizarTarea(generics.UpdateAPIView):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer

    def put(self, request, pk):
        tarea = get_object_or_404(Tarea, pk=pk)
        serializer = TareaSerializer(tarea, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'success': True, 'detail': 'Tarea actualizada correctamente.', 'data': serializer.data}, status=status.HTTP_200_OK)


# Eliminar tarea
class EliminarTarea(generics.DestroyAPIView):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer

    def delete(self, request, pk):
        tarea = get_object_or_404(Tarea, pk=pk)
        tarea.delete()
        return Response({'success': True, 'detail': 'Tarea eliminada correctamente.'}, status=status.HTTP_204_NO_CONTENT)


# Filtrar tareas por fecha límite
class TareaByFecha(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get(self, request, fecha):
        tareas = Tarea.objects.filter(fecha_limite=fecha)
        if not tareas:
            raise NotFound('No se encontraron tareas en esa fecha.')
        serializer = TareaSerializer(tareas, many=True)
        return Response({'success': True, 'detail': 'Tareas por fecha.', 'data': serializer.data}, status=status.HTTP_200_OK)


# Filtrar tareas por rango de fechas
class TareaByRangoFechas(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get(self, request, inicio, fin):
        tareas = Tarea.objects.filter(fecha_limite__range=[inicio, fin])
        if not tareas:
            raise NotFound('No se encontraron tareas en ese rango.')
        serializer = TareaSerializer(tareas, many=True)
        return Response({'success': True, 'detail': 'Tareas por rango de fechas.', 'data': serializer.data}, status=status.HTTP_200_OK)


# Filtrar tareas por persona
class TareaByPersona(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get(self, request, documento):
        persona = Persona.objects.filter(documento=documento).first()
        if not persona:
            raise NotFound('No existe persona con ese documento.')
        tareas = Tarea.objects.filter(persona=persona)
        serializer = TareaSerializer(tareas, many=True)
        return Response({'success': True, 'detail': f'Tareas de {persona.nombre}', 'data': serializer.data}, status=status.HTTP_200_OK)
