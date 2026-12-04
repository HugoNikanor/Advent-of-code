import Data.Vector (Vector (..), (!), (!?))
import Data.Vector qualified as V
import Data.Maybe

type Point = (Int, Int)
type Line = (Point, Point)
type Square = (Point, Point, Point, Point)

type WorldGrid = Vector (Vector Char)
data World = World WorldGrid [Point]

findSquareFromLine :: WorldGrid -> Line -> Maybe Square
findSquareFromLine grid (p0@(x, y), p1@(nx, ny))
    = let dx = nx - x
          dy = ny - y
          my = ny + dx
          mx = nx - dy
          oy = my - dy
          ox = mx - dx
       in if ((grid !? my >>= (!? mx)) == Just '#' && 
              (grid !? oy >>= (!? ox)) == Just '#')
            then Just (p0, p1, (mx, my), (ox, oy))
            else Nothing

findSquaresFromPoint :: World -> Point -> [Square]
findSquaresFromPoint world@(World grid tree_list) pt@(x, y)
    = catMaybes [findSquareFromLine grid (pt, pt') 
                | pt'@(nx, ny) <- tree_list
                , nx > x && ny >= y]

main :: IO ()
main = do
    rawWorld <- getContents
    let world_grid = V.fromList $ V.fromList <$> (lines rawWorld)
    let tree_list = [(x, y)
                     | x <- [0..V.length (world_grid ! 0) - 1]
                     , y <- [0..V.length world_grid - 1]
                     , world_grid ! y ! x == '#']
    let world = World world_grid tree_list
    print $ length . concat $ findSquaresFromPoint world <$> tree_list
    -- print tree_list
