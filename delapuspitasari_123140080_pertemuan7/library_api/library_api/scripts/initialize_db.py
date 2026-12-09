import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        cat_tech = dbsession.query(Category).filter_by(name='Teknologi & Pemrograman').first()
        if not cat_tech:
            cat_tech = Category(
                name='Teknologi & Pemrograman',
                description='Buku referensi rekayasa perangkat lunak dan ilmu komputer',
            )
            dbsession.add(cat_tech)
            dbsession.flush()

        cat_fiction = dbsession.query(Category).filter_by(name='Sastra & Fiksi').first()
        if not cat_fiction:
            cat_fiction = Category(
                name='Sastra & Fiksi',
                description='Novel dan karya sastra populer',
            )
            dbsession.add(cat_fiction)
            dbsession.flush()

        seed_books = [
            Book(
                title='Clean Architecture',
                author='Robert C. Martin',
                isbn='978-0134494166',
                stock=12,
                summary='Panduan struktur arsitektur perangkat lunak',
                category_id=cat_tech.id,
            ),
            Book(
                title='Bumi Manusia',
                author='Pramoedya Ananta Toer',
                isbn='978-9799731234',
                stock=8,
                summary='Novel sejarah klasik Indonesia',
                category_id=cat_fiction.id,
            ),
        ]
        for book in seed_books:
            if not dbsession.query(Book).filter_by(isbn=book.isbn).first():
                dbsession.add(book)


if __name__ == '__main__':
    main()