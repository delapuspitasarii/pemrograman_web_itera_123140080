import uuid
import pytest
from webtest import TestApp

from library_api import main
from library_api.models import get_engine
from library_api.models.meta import Base


@pytest.fixture
def testapp(tmp_path):
    db_path = tmp_path / 'test_library.sqlite'
    settings = {
        'sqlalchemy.url': f'sqlite:///{db_path}',
        'tm.manager_hook': 'pyramid_tm.explicit_manager',
    }
    engine = get_engine(settings)
    Base.metadata.create_all(engine)
    app = main({}, **settings)
    yield TestApp(app)
    engine.dispose()

    
def test_home_endpoint(testapp):
    res = testapp.get('/', status=200)
    assert res.json['status'] == 'ok'
    assert res.json['service'] == 'LibraryAPI'


def test_category_crud_flow(testapp):
    unique_name = f'Sains-{uuid.uuid4().hex[:6]}'

    # 1. Create Category (POST 201)
    create_res = testapp.post_json(
        '/api/v1/categories',
        {'name': unique_name, 'description': 'Koleksi buku ilmu pengetahuan'},
        status=201,
    )
    cat_id = create_res.json['id']
    assert create_res.json['name'] == unique_name

    # 2. Validation Error - Duplicate Name (POST 400)
    testapp.post_json(
        '/api/v1/categories',
        {'name': unique_name},
        status=400,
    )

    # 3. Get All & Detail Category (GET 200)
    assert len(testapp.get('/api/v1/categories', status=200).json) >= 1
    assert testapp.get(f'/api/v1/categories/{cat_id}', status=200).json['id'] == cat_id

    # 4. Update Category (PUT 200)
    update_res = testapp.put_json(
        f'/api/v1/categories/{cat_id}',
        {'description': 'Deskripsi diperbarui'},
        status=200,
    )
    assert update_res.json['description'] == 'Deskripsi diperbarui'

    # 5. Delete Category (DELETE 204) & Verify 404
    testapp.delete(f'/api/v1/categories/{cat_id}', status=204)
    testapp.get(f'/api/v1/categories/{cat_id}', status=404)


def test_book_crud_and_relationship(testapp):
    unique_cat = f'Coding-{uuid.uuid4().hex[:6]}'
    unique_isbn = f'978-{uuid.uuid4().int % 10000000000:010d}'

    cat_res = testapp.post_json(
        '/api/v1/categories',
        {'name': unique_cat, 'description': 'Buku coding'},
        status=201,
    )
    cat_id = cat_res.json['id']

    # 1. Create Book (POST 201)
    book_res = testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Python Crash Course',
            'author': 'Eric Matthes',
            'isbn': unique_isbn,
            'stock': 10,
            'summary': 'Panduan praktis belajar Python',
            'category_id': cat_id,
        },
        status=201,
    )
    book_id = book_res.json['id']
    assert book_res.json['title'] == 'Python Crash Course'
    assert book_res.json['category']['name'] == unique_cat

    # 2. Validation Error - Category tidak ditemukan (POST 400)
    testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Buku Invalid',
            'author': 'Anonim',
            'isbn': '978-0000000000',
            'stock': 1,
            'category_id': 999999,
        },
        status=400,
    )

    # 3. Get All & Detail Book (GET 200)
    assert len(testapp.get('/api/v1/books', status=200).json) >= 1
    assert testapp.get(f'/api/v1/books/{book_id}', status=200).json['isbn'] == unique_isbn

    # 4. Update Book (PUT 200)
    upd_res = testapp.put_json(
        f'/api/v1/books/{book_id}',
        {'stock': 15},
        status=200,
    )
    assert upd_res.json['stock'] == 15

    # 5. Delete Book (DELETE 204) & Verify 404
    testapp.delete(f'/api/v1/books/{book_id}', status=204)
    testapp.get(f'/api/v1/books/{book_id}', status=404)