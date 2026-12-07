from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
@view_config(route_name='api_home', renderer='json')
def home(request):
    return {
        'status': 'success',
        'message': 'Pyramid Mahasiswa RESTful API',
        'endpoints': {
            'mahasiswa': '/api/mahasiswa',
            'matakuliah': '/api/matakuliah',
        },
    }
