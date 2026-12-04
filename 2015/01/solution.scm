#!/usr/bin/guile -s
!#

(use-modules (ice-9 rdelim)
             (srfi srfi-1)
             (srfi srfi-26))

(define input (call-with-input-file "input" (cut read-delimited "" <>)))

(display "Part 1:")
(newline)
(display
  (- (count (cut char=? <> #\() (string->list input))
     (count (cut char=? <> #\)) (string->list input))))
(newline)

(display "Part 2:")
(newline)
(display
 (let loop ((floor 0)
            (step 0)
            (steps (filter (cut memv <> '(#\( #\))) (string->list input))))
   (if (negative? floor)
       step
       (loop (+ floor (if (char=? (car steps) #\() 1 -1))
             (1+ step)
             (cdr steps)))))
(newline)
