from pyramid.view import view_config
from pyramid.response import Response
from ..models import Matakuliah
import json

@view_config(route_name='api_matakuliah', renderer='json', request_method='GET')
def get_all_matakuliah(request):
    query = request.dbsession.query(Matakuliah).all()
    return [mk.to_dict() for mk in query]

@view_config(route_name='api_matakuliah_id', renderer='json', request_method='GET')
def get_matakuliah(request):
    mk_id = request.matchdict.get('id')
    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if not mk:
        return Response(json_body={'error': 'Matakuliah not found'}, status=404)
    return mk.to_dict()

@view_config(route_name='api_matakuliah', renderer='json', request_method='POST')
def create_matakuliah(request):
    try:
        data = request.json_body
        required = ['kode_mk', 'nama_mk', 'sks', 'semester']
        if not all(k in data for k in required):
            return Response(json_body={'error': 'Incomplete data'}, status=400)
        
        if data['sks'] <= 0 or data['semester'] <= 0:
            return Response(json_body={'error': 'SKS and Semester must be positive integers'}, status=400)

        new_mk = Matakuliah(
            kode_mk=data['kode_mk'],
            nama_mk=data['nama_mk'],
            sks=data['sks'],
            semester=data['semester']
        )
        request.dbsession.add(new_mk)
        return {'status': 'success', 'message': 'Matakuliah created'}
    except Exception as e:
        return Response(json_body={'error': str(e)}, status=400)

@view_config(route_name='api_matakuliah_id', renderer='json', request_method='PUT')
def update_matakuliah(request):
    mk_id = request.matchdict.get('id')
    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if not mk:
        return Response(json_body={'error': 'Matakuliah not found'}, status=404)
    
    try:
        data = request.json_body
        mk.kode_mk = data.get('kode_mk', mk.kode_mk)
        mk.nama_mk = data.get('nama_mk', mk.nama_mk)
        mk.sks = data.get('sks', mk.sks)
        mk.semester = data.get('semester', mk.semester)
        return {'status': 'success', 'message': 'Matakuliah updated'}
    except Exception as e:
        return Response(json_body={'error': str(e)}, status=400)

@view_config(route_name='api_matakuliah_id', renderer='json', request_method='DELETE')
def delete_matakuliah(request):
    mk_id = request.matchdict.get('id')
    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if not mk:
        return Response(json_body={'error': 'Matakuliah not found'}, status=404)
    
    request.dbsession.delete(mk)
    return {'status': 'success', 'message': 'Matakuliah deleted'}
