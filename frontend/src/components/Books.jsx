import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';

function Books() {
  const [data, setData] = useState(null);
  const [dataFav, setDataFav] = useState([]); // Массив объектов избранных книг
  const [dataFavIds, setDataFavIds] = useState([]); // Массив идентификаторов избранных книг
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('access_token') || '');

  useEffect(() => {
    setToken(localStorage.getItem('access_token') || '');

    const fetchData = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/books/get');
        if (!response.ok) {
          throw new Error('Ошибка сети');
        }
        const result = await response.json();
        setData(result);
        setLoading(false);
      } catch (err) {
        setError(err.message);
        setLoading(false);
      }
    };

    const fetchDataFav = async () => {
      try {
        const headers = {
          'Authorization': `Bearer ${token}`,
          'accept': 'application/json'
        };

        const response = await fetch('http://localhost:8000/api/favourites/get', { headers });

        if (!response.ok) {
          throw new Error('Ошибка сети');
        }

        const result = await response.json();
        setDataFav(result);
        setDataFavIds(result.map(b => b.book_id));
        console.log("Избранные:", dataFavIds);
        setLoading(false);
      } catch (err) {
        setError(err.message);
        setLoading(false);
      }
    };

    fetchData();
    if (token) {
      fetchDataFav();
    }
  }, []);

  async function addFavourite(id) {
    setToken(localStorage.getItem('access_token') || '');
    console.log(token);
    try {
      const headers = {
        'Authorization': `Bearer ${token}`,
        'accept': 'application/json'
      };

      const formData = new FormData();
      formData.append('book_id', id);

      const response = await fetch('http://localhost:8000/api/add-favourite', {
        headers,
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Ошибка сети');
      }

      const result = await response.json();
      // Сразу обновляем локальное состояние избранных книг
      setDataFav(prev => [...prev, { book_id: id }]); // Добавляем новую запись
      setDataFavIds(prev => [...prev, id]); // Добавляем новый идентификатор

      alert('Книга добавлена в избранное!');
    } catch (err) {
      setError(err.message);
    }
  }

  async function deleteFavourite(id) {
    setToken(localStorage.getItem('access_token') || '');
    console.log(token);
    try {
      const headers = {
        'Authorization': `Bearer ${token}`,
        'accept': 'application/json'
      };

      const formData = new FormData();
      formData.append('book_id', id);

      const response = await fetch('http://localhost:8000/api/delete-favourite', {
        headers,
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Ошибка сети');
      }

      const result = await response.json();
      // Удаляем книгу из локальных данных
      setDataFav(prev => prev.filter(book => book.book_id !== id));
      setDataFavIds(prev => prev.filter(i => i !== id));

      alert('Книга удалена из избранного!');
    } catch (err) {
      setError(err.message);
    }
  }

  if (loading) return <div>Загрузка...</div>;
  if (error) return <div>Ошибка: {error}</div>;

  return (
    <div class="container">
      <div class="grid5columns">
        {data?.map((item) => (
          <div class="book" key={item.id}>
            <p>{item.name}</p>
            {token ? (
              dataFavIds.includes(item.id) ? /* Проверяем наличие книги в избранном */
                <button onClick={() => deleteFavourite(item.id)}>Из избранного</button> :
                <button onClick={() => addFavourite(item.id)}>В избранное</button>
            ) : ''}
            <Link to={`/books/${item.id}`}>
              <img src={`../img/${item.img}.jfif`} alt="book" />
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Books;