import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';

function Favourites() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('access_token') || '');

  useEffect(() => {
    setToken(localStorage.getItem('access_token') || '');
    console.log('token' + token)

    const fetchData = async () => {
      try {
        // Заголовок с Bearer-токеном
        const headers = {
          'Authorization': `Bearer ${token}`,
          'accept': 'application/json'
        };

        const response = await fetch('http://localhost:8000/api/favourites/get', { headers });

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

    fetchData();
  }, []); // Пустой массив зависимостей = вызов при монтировании компонента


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
      setData(prev => prev.filter(book => book.book_id !== id));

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
        {data &&
          data.map((item) => (
            <div class="book">
                <p>{item.book_title}</p>
                <button onClick={() => deleteFavourite(item.book_id)}>Из избранного</button>
                <Link to={`/books/${item.book_id}`} key={item.book_id}>
                <img src={`../img/${item.book_img}.jfif`} alt="book" />
            </Link>
              </div>
          ))}
      </div>
    </div>
  );
}

export default Favourites;