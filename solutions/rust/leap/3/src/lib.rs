pub fn is_leap_year(year: u64) -> bool {
    //todo!("true if {year} is a leap year")
    (year.is_multiple_of(4) && !year.is_multiple_of(100)) || year.is_multiple_of(400)
}
