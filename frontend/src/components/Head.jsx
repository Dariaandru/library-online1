import React, {useEffect, useState} from 'react';
import {Link} from "react-router-dom"


function Head() {
    const [token, setToken] = useState('');
    useEffect(() => {
        setToken(localStorage.getItem('access_token') || '')

    }, []);


    return (
        <React.Fragment>
            <div class="header">

                <div class="container navigation">
                    <Link to="/login">Авторизация</Link>

                    {token? <Link to="/favourites">Избранное</Link>: ''}
                    <Link to="/">Книги</Link>
                    {token? <div class="mb20">Вы авторизованы</div> : ''}

                </div>
            </div>
        </React.Fragment>
    )

}

export default Head;