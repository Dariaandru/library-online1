import React, {useEffect, useState} from 'react';
import {Routes, Route} from "react-router-dom"
import Head from './components/Head';
import Books from './components/Books';
import Book from './components/Book';
import Login from './components/Login';
import Favourites from './components/Favourites';


function App() {

    return (
        <React.Fragment>
            <Head></Head>
            <Routes>
                <Route
                    path={'/'}
                    element={<Books />}
                />
                <Route
                    path={'/login'}
                    element={<Login />}
                />
                <Route
                    path={'/favourites'}
                    element={<Favourites  />}
                />
                <Route
                    path={'/books/:id'}
                    element={<Book />}
                />
            </Routes>
        </React.Fragment>
    )

}

export default App;