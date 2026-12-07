from pyramid.view import view_config
from pyramid.response import Response
from ..models import Mahasiswa


@view_config(route_name='api_mahasiswa', renderer='json', request_method='GET')
def get_all_mahasiswa(request):
    query = request.dbsession.query(Mahasiswa).all()
    return [mhs.to_dict() for mhs in query]


@view_config(route_name='api_mahasiswa_id', renderer='json', request_method='GET')
def get_mahasiswa(request):
    mhs_id = request.matchdict.get('id')
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if not mhs:
        return Response(json_body={'error': 'Mahasiswa not found'}, status=404)
    return mhs.to_dict()


@view_config(route_name='api_mahasiswa', renderer='json', request_method='POST')
def create_mahasiswa(request):
    try:
        data = request.json_body
        required = ['nim', 'nama', 'jurusan']
        if not all(k in data for k in required):
            return Response(json_body={'error': 'Incomplete data'}, status=400)

        if request.dbsession.query(Mahasiswa).filter_by(nim=data['nim']).first():
            return Response(json_body={'error': 'NIM already exists'}, status=400)

        new_mhs = Mahasiswa(
            nim=data['nim'],
            nama=data['nama'],
            jurusan=data['jurusan'],
        )
        request.dbsession.add(new_mhs)
        return {'status': 'success', 'message': 'Mahasiswa created'}
    except Exception as e:
        return Response(json_body={'error': str(e)}, status=400)


@view_config(route_name='api_mahasiswa_id', renderer='json', request_method='PUT')
def update_mahasiswa(request):
    mhs_id = request.matchdict.get('id')
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if not mhs:
        return Response(json_body={'error': 'Mahasiswa not found'}, status=404)

    try:
        data = request.json_body
        mhs.nim = data.get('nim', mhs.nim)
        mhs.nama = data.get('nama', mhs.nama)
        mhs.jurusan = data.get('jurusan', mhs.jurusan)
        return {'status': 'success', 'message': 'Mahasiswa updated'}
    except Exception as e:
        return Response(json_body={'error': str(e)}, status=400)


@view_config(route_name='api_mahasiswa_id', renderer='json', request_method='DELETE')
def delete_mahasiswa(request):
    mhs_id = request.matchdict.get('id')
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if not mhs:
        return Response(json_body={'error': 'Mahasiswa not found'}, status=404)

    request.dbsession.delete(mhs)
    return {'status': 'success', 'message': 'Mahasiswa deleted'}
