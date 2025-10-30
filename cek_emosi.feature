Feature: Cek Emosi dari Komentar YouTube
  As a user
  I want to check the emotion from YouTube comments
  So that I can know the emotional tendency from the video comments

  Scenario: Analisis emosi dari komentar YouTube
    Given I am on "halaman_beranda"
    Then I should see "Deteksi Emosi dari Komentar YouTube"

    When I fill in "youtube_url" with "https://www.youtube.com/watch?v=Sq1s564ukTI"
    Then the "youtube_url" field should contain "https://www.youtube.com/watch?v=Sq1s564ukTI"

    When I fill in "jumlah" with "50"
    Then the "jumlah" field should contain "50"

    When I press "Analisis"
    Then I should see "Hasil Analisis Emosi Komentar"
    And I should see "Distribusi Emosi Komentar"
    And I should see "Detail Emosi"
