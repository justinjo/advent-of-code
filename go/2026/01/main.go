package main

import (
	"bufio"
	"fmt"
	"log"
	"maps"
	"os"
	"slices"
	"strconv"
)

func partOne(input []int) int {
	counter := make(map[int]int)
	for _, id := range input {
		counter[id]++
	}

	idsByCount := slices.Collect(maps.Keys(counter))

	slices.SortFunc(idsByCount, func(a, b int) int {
		return counter[b] - counter[a]
	})

	return idsByCount[0] * idsByCount[1] * idsByCount[2]
}

func partTwo(input []int) int {
	counter := make(map[int]int)
	for _, id := range input {
		counter[id]++
	}

	idsByCount := slices.Collect(maps.Keys(counter))

	slices.SortFunc(idsByCount, func(a, b int) int {
		return counter[a] - counter[b]
	})

	return idsByCount[0] * idsByCount[1] * idsByCount[2]
}

func main() {
	file, err := os.Open("advent_2026_day_01.txt")
	if err != nil {
		log.Fatal(err)
	}
	
	defer file.Close()

	scanner := bufio.NewScanner(file)
	var input []int
	for scanner.Scan() {
		value, err := strconv.Atoi(scanner.Text())
		if err != nil {
			log.Fatal(err)
		}
		input = append(input, value)
	}
	if err := scanner.Err(); err != nil {
		log.Fatal(err)
	}

	fmt.Println("Advent of Code 2026 - Day 01")
	fmt.Println("Part One:", partOne(input))
	fmt.Println("Part Two:", partTwo(input))
}
