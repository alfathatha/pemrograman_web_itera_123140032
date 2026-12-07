import argparse
import sys

from pyramid.paster import bootstrap, setup_logging

from ..models import Mahasiswa, Matakuliah
from ..models.meta import Base


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument('config_uri', help='Configuration file, e.g., development.ini')
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    with env['request'].tm:
        dbsession = env['request'].dbsession
        engine = dbsession.bind
        Base.metadata.create_all(engine)

        # Seeding Matakuliah
        if not dbsession.query(Matakuliah).filter_by(kode_mk='IF2110').first():
            dbsession.add_all([
                Matakuliah(kode_mk='IF2110', nama_mk='Pemrograman Web', sks=3, semester=3),
                Matakuliah(kode_mk='IF3140', nama_mk='Basis Data', sks=4, semester=5),
                Matakuliah(kode_mk='IF4001', nama_mk='Kecerdasan Buatan', sks=3, semester=7),
            ])

        # Seeding Mahasiswa
        if not dbsession.query(Mahasiswa).filter_by(nim='124140032').first():
            dbsession.add_all([
                Mahasiswa(nim='124140032', nama='Alfath Atha Muhana', jurusan='Teknik Informatika'),
            ])

        print('Database siap dan data contoh telah diisi.')


if __name__ == '__main__':
    main()
