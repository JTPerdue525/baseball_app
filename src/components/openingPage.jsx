import croppedBaseball from '../assets/cropped_baseball.png'
import { Link } from 'react-router-dom'
import './openingPage.css'

// Opening Page of the baseball app

function OpeningPage() {
  return (
    <div className="opening-page">
      <h1 className="title">Baseball App</h1>
      <img
        src={croppedBaseball}
        alt="Baseball"
        className="baseball"
      />
      <Link to="/search" className="play-button">
        Play Ball
      </Link>
    </div>
  )
}

export default OpeningPage
