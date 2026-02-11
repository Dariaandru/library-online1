import { useState, useEffect } from 'react';
import {Link} from "react-router-dom"
import { useParams } from "react-router-dom";

function Book() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const { id } = useParams(); // Здесь извлекается параметр `id`

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/book/get?book_id=${id}`);
        console.log(response)
        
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
  }, []); // Пустой массив зависимостей = вызов при mount

  if (loading) return <div>Загрузка...</div>;
  if (error) return <div>Ошибка: {error}</div>;

  return (
    <div class="container">
        <Link to="/">В список</Link>

        <div class="book-item" key={data.id}>
          <p>{data.name}</p>
          <img src={`../img/${data.img}.jfif` } alt="book"></img>
          <p> Автор: {data.author}</p>
          <p> Год издания: {data.year}</p>
        </div>
    </div>

  );
}

export default Book