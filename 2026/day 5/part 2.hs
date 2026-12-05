import Data.Char (digitToInt)
import Data.List (nub, sort)


data Button = Append Int | Times Int | Divide Int | Replace Char Char | Oct | Bksp | None
    deriving(Show, Eq)

buttons :: [Button]
-- buttons = [Append 9, Times 9, Divide 2, Replace '1' '9', Oct, Bksp]
buttons = [Times 5, Oct, Append 7, Replace '0' '9', Bksp, Append 8, Replace '1' '9', Divide 3, Times 6]


apply :: Button -> Int -> Int
apply (Append x) = (+x) . (*10)
apply (Times x) = (*x)
apply (Divide x) = flip div x
apply (Replace x y) = read . map f . show where
    f :: Char -> Char
    f v = if x == v then y else v
apply (Oct) = read . reverse . f where
    f 0 = "0"
    f x = show (mod x 8) ++ f (div x 8)
apply (Bksp) = flip div 10
apply (None) = id

applyButtonsTo :: Int ->  [Int]
applyButtonsTo x = nub (map (flip apply x) buttons)

-- >>> findSome2
-- [0,0,7,9,0,8,0,0,0]

findAll :: [Int] -> [Int]
findAll xs = if xs == []
        then findAll (applyButtonsTo 0)
        else if xs == xs'
            then xs
            else findAll xs' where

    xs' = (filter (<10000) . nub . concat) (map applyButtonsTo xs)

-- >>> sum (findAll [])
-- 42615836
