import pytest

from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Что делать')

        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('name', ['', 'А' * 41])
    def test_add_new_book_invalid_name_not_added(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert name not in collector.get_books_genre()

    def test_add_new_book_same_book_added_once(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Гордость и предубеждение')

        assert len(collector.get_books_genre()) == 1

    def test_add_new_book_added_book_has_empty_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')

        assert collector.get_book_genre('Гордость и предубеждение') == ''

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre_sets_genre(self, genre):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.set_book_genre('Гордость и предубеждение', genre)

        assert collector.get_book_genre('Гордость и предубеждение') == genre

    def test_set_book_genre_invalid_genre_not_set(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.set_book_genre('Гордость и предубеждение', 'Роман')

        assert collector.get_book_genre('Гордость и предубеждение') == ''

    def test_get_books_with_specific_genre_returns_books_with_selected_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Что делать')
        collector.set_book_genre('Гордость и предубеждение', 'Комедии')
        collector.set_book_genre('Что делать', 'Фантастика')

        assert collector.get_books_with_specific_genre('Комедии') == ['Гордость и предубеждение']

    def test_get_books_genre_returns_books_dictionary(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')

        assert collector.get_books_genre() == {'Гордость и предубеждение': ''}

    def test_get_books_for_children_does_not_return_books_with_age_rating(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Оно')
        collector.set_book_genre('Гордость и предубеждение', 'Комедии')
        collector.set_book_genre('Оно', 'Ужасы')

        assert collector.get_books_for_children() == ['Гордость и предубеждение']

    def test_add_book_in_favorites_added_book_is_in_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')

        assert 'Гордость и предубеждение' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_same_book_added_once(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')

        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_book_removed_from_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')
        collector.delete_book_from_favorites('Гордость и предубеждение')

        assert 'Гордость и предубеждение' not in collector.get_list_of_favorites_books()