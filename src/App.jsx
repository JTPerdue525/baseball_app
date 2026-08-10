import { BrowserRouter, Routes, Route } from 'react-router-dom'
import OpeningPage from './components/openingPage'
import Search from './components/search'

function App() {
  return (
    <BrowserRouter>
      <div className="OpeningPageContainer">
        <Routes>
          <Route path="/" element={<OpeningPage />} />
          <Route path="/search" element={<Search />} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App
