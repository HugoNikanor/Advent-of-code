import Control.Monad
import Data.Maybe

executePattern' :: [Maybe Char] -> [Maybe Char] -> [Char] -> Maybe [Maybe Char]
executePattern' prev [] [] = Just prev
-- pattern fully matched this string prefix
-- restart on the next part of the string
executePattern' prev [] cs = executePattern' [] prev cs
-- string ended with full match, this pattern works
executePattern' prev rem [] = Just (prev ++ rem)
executePattern' prev (p : ps) ('?' : cs)
    = executePattern' (prev ++ [p]) ps cs
executePattern' prev (Just p : ps) (c : cs)
    | p == c = executePattern' (prev ++ [Just p]) ps cs
    | otherwise = Nothing
executePattern' prev (Nothing : ps) (c : cs)
    = executePattern' (prev ++ [Just c]) ps cs
    
findPattern :: String -> Int -> Maybe [Maybe Char]
findPattern string length 
    = executePattern' [] (take length $ repeat Nothing) string

findPatterns :: String -> [Maybe [Maybe Char]]
findPatterns string = findPattern string <$> [1..length string]

findBestPattern :: String -> [Maybe Char]
findBestPattern = fromJust . msum . findPatterns

renderPattern :: [Maybe Char] -> [Char]
renderPattern = map renderChar
    where renderChar (Just c) = c
          renderChar Nothing = '?'

main :: IO ()
main = do
    input <- lines <$> getContents
    when False $ do
        forM_ input $ \line -> do
            putStr line
            putStr ":\t"
            putStrLn . renderPattern $ findBestPattern line

    putStrLn "Part 1:"
    putStrLn $ show . sum $ map (length . findBestPattern) input

    putStrLn "Part 2:"
    putStrLn $ show . length . findBestPattern $ concat $ input
